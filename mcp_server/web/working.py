"""Host-checked Streamable HTTP, browser inspector and JSON API."""
from a2wsgi import WSGIMiddleware
from flask import Flask,Response,jsonify,request,send_from_directory
from starlette.datastructures import Headers
from starlette.responses import PlainTextResponse
from mcp.server.mcpserver.exceptions import ResourceError,ToolError
from mcp.server.transport_security import TransportSecuritySettings

from boards.mcp_logging.working import arguments,item_count,log_http,resource as resource_detail
from mcp_server.catalog.working import summary
from mcp_server.images.working import image_bytes
from mcp_server.registry.working import invoke,read,schemas
from mcp_server.storage.working import HERE,board_dir


def web(server):
    app = Flask(__name__,static_folder=None)
    app.config["MAX_CONTENT_LENGTH"] = 65536
    tools = schemas(server)
    names = {t["name"] for t in tools}

    @app.before_request
    def describe_query():
        scope = request.environ.get("asgi.scope", {})
        if request.path == "/api/resource":
            scope["oomp.detail"] = resource_detail(request.args.get("uri"))
        elif request.endpoint in ("image", "schematic"):
            scope["oomp.detail"] = arguments(request.args)

    @app.get("/")
    def home():
        return send_from_directory(HERE/"web","index.html")

    @app.get("/health")
    def health():
        data = summary()
        return jsonify(status="ok" if data["boards"] else "empty",boards=data["boards"],
                       invalid=data["invalid"],tools=len(tools))

    @app.get("/api/tools")
    def listing():
        return jsonify(tools=tools)

    @app.get("/docs/<audience>")
    def docs(audience):
        filename = {"human":"README.md","ai":"AI.md"}.get(audience)
        if not filename:
            return jsonify(error="Unknown document"),404
        return send_from_directory(HERE,filename,mimetype="text/plain")

    @app.get("/image/<identifier>/<layer>")
    def image(identifier,layer):
        try:
            data = image_bytes(board_dir(identifier),layer,request.args.get("net"))
            return Response(data,mimetype="image/png",headers={"Cache-Control":"no-store"})
        except (ValueError,OSError) as exc:
            return jsonify(error=str(exc)),400

    @app.get("/schematic/<identifier>/<int:sheet>")
    def schematic(identifier,sheet):
        from mcp_server.schematic.images.working import view
        try:
            data,_ = view(board_dir(identifier),sheet,request.args.get("reference",""),
                          span_mm=float(request.args.get("span","85")),unit=request.args.get("unit",""))
            return Response(data,mimetype="image/png",headers={"Cache-Control":"no-store"})
        except (ValueError,OSError) as exc:
            return jsonify(error=str(exc)),400

    @app.get("/api/resource")
    def resource():
        try:
            item = read(server,request.args.get("uri",""))
            return Response(item.content,mimetype=item.mime_type,headers={"X-Content-Type-Options":"nosniff"})
        except (ResourceError,ValueError):
            return jsonify(error="Resource unavailable"),404

    @app.post("/api/tools/<name>")
    def call(name):
        if name not in names:
            return jsonify(error="Unknown tool"),404
        try:
            values = request.get_json(silent=True)
            scope = request.environ.get("asgi.scope", {})
            scope["oomp.detail"] = arguments(values)
            result = invoke(server,name,values)
            scope["oomp.outcome"] = item_count(result)
            return jsonify(result)
        except (ToolError,ValueError,OSError) as exc:
            return jsonify(error=str(exc)),400

    return app


def http_app(server,port,*,lan=False):
    hosts = {f"127.0.0.1:{port}",f"localhost:{port}"}
    if lan:
        hosts.add(f"oompprojectmcp.bv:{port}")
    app = server.streamable_http_app(stateless_http=True,json_response=False,max_request_body_size=65536,
        transport_security=TransportSecuritySettings(validate_host=False,validate_origin=False))
    app.mount("/",WSGIMiddleware(web(server)))

    async def guarded(scope,receive,send):
        if scope["type"]=="http":
            headers = Headers(scope=scope)
            host = headers.get("host","").lower()
            origins = headers.getlist("origin")
            if (len(headers.getlist("host"))!=1 or host not in hosts or
                    (origins and origins != ["http://"+host])):
                return await PlainTextResponse("Forbidden",403)(scope,receive,send)
        return await app(scope,receive,send)
    return log_http(guarded)

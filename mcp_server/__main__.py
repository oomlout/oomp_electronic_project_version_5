"""OOMP electronic project reference server and local CLI."""
import argparse
import asyncio
import json
import logging
import sys

from mcp.server.mcpserver.exceptions import ResourceError, ToolError
from mcp_server.registry.working import discover,invoke,read,schemas
from mcp_server.storage.working import ROOT


async def serve_local(app,host,port,signal):
    import uvicorn
    from boards.mcp_logging.working import logger
    # Keep HTTP access lines on stdout. Stdio MCP uses the SDK's stderr logging.
    logger.handlers = [logging.StreamHandler(sys.stdout)]
    logger.propagate = False
    server = uvicorn.Server(uvicorn.Config(app,host=host,port=port,proxy_headers=False,ws="none",access_log=False))
    signal.unlink(missing_ok=True)
    async def monitor():
        while not server.should_exit:
            await asyncio.sleep(1)
            if signal.is_file():
                signal.unlink(missing_ok=True)
                server.should_exit = True
    watcher = asyncio.create_task(monitor())
    try:
        await server.serve()
    finally:
        watcher.cancel()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command",required=True)
    serve = commands.add_parser("serve",help="Local web UI, API and Streamable HTTP MCP")
    serve.add_argument("--port",type=int,default=8900)
    serve.add_argument("--host",choices=("127.0.0.1","0.0.0.0"),default="127.0.0.1")
    stop = commands.add_parser("stop",help="Request a graceful shutdown of this checkout's local HTTP server")
    stop.add_argument("--port",type=int,default=8900)
    commands.add_parser("stdio")
    commands.add_parser("list")
    commands.add_parser("read").add_argument("uri")
    call = commands.add_parser("call")
    call.add_argument("name")
    call.add_argument("arguments",nargs="?",default="{}",help="JSON object, or - for stdin")
    args = parser.parse_args()
    server = discover()
    try:
        if args.command=="stdio":
            asyncio.run(server.run_stdio_async())
            return
        if args.command in ("serve","stop"):
            from mcp_server.web.working import http_app
            if not 1<=args.port<=65535:
                parser.error("Choose a valid port")
            signal = ROOT/"build/mcp"/f"stop-{args.port}"
            if args.command=="stop":
                signal.parent.mkdir(parents=True,exist_ok=True)
                signal.touch()
                print(f"Requested shutdown on port {args.port}")
                return
            app = http_app(server,args.port,lan=args.host=="0.0.0.0")
            asyncio.run(serve_local(app,args.host,args.port,signal))
            return
        if args.command=="read":
            data = read(server,args.uri).content
            sys.stdout.buffer.write(data if isinstance(data,bytes) else data.encode())
            return
        if args.command=="list":
            output = schemas(server)
        else:
            value = sys.stdin.read() if args.arguments=="-" else args.arguments
            output = invoke(server,args.name,json.loads(value))
        print(json.dumps(output,indent=2))
    except (ToolError,ResourceError,ValueError,OSError) as error:
        print(json.dumps(dict(error=str(error))),file=sys.stderr)
        return 1


if __name__=="__main__":
    sys.exit(main())

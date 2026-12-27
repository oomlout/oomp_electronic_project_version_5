def test_lan_host_guard():
    import asyncio
    from mcp_server.registry.working import discover
    from mcp_server.web.working import http_app

    apps = {lan:http_app(discover(),8900,lan=lan) for lan in (False,True)}
    async def request(host,origin,lan):
        statuses = []
        async def receive():
            return {"type":"http.request","body":b""}
        async def send(message):
            if "status" in message:
                statuses.append(message["status"])
        scope = dict(type="http",method="GET",path="/api/tools",query_string=b"",
                     headers=[(b"host",host),(b"origin",origin)],http_version="1.1",scheme="http")
        await apps[lan](scope,receive,send)
        return statuses[0]
    name = b"oompprojectmcp.bv:8900"
    assert asyncio.run(request(name,b"http://"+name,False)) == 403
    assert asyncio.run(request(name,b"http://other.invalid",True)) == 403
    assert asyncio.run(request(name,b"http://"+name,True)) == 200

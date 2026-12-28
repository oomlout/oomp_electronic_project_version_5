import asyncio
import logging
from types import SimpleNamespace

from starlette.testclient import TestClient

from boards.mcp_logging.working import log_mcp, logger
from mcp_server.registry.working import discover
from mcp_server.web.working import http_app


def test_http_summaries(caplog):
    server = discover()

    @server.tool(structured_output=True)
    def lookup(query: str) -> dict:
        return {"items": ["private response"], "total": 3}

    caplog.set_level(logging.INFO, logger=logger.name)
    with TestClient(http_app(server, 8900), base_url="http://localhost:8900") as client:
        def post(method, **params):
            return client.post("/mcp", headers={"Accept": "application/json, text/event-stream"},
                               json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params})

        assert post("tools/list").status_code == 200
        result = post("tools/call", name="lookup", arguments={"query": "A\nB" + "x"*300})
        assert "private response" in result.text
        assert post("tools/call", name="lookup", arguments={}).status_code == 200
        assert post("resources/read", uri="oomp-project://docs/agent").status_code == 200
        assert client.post("/api/tools/lookup", json={"query": "accelerometer"}).status_code == 200
        assert client.get("/health?token=secret", headers={"Origin": "http://other"}).status_code == 403

    lines = [record.getMessage() for record in caplog.records if record.name == logger.name]
    assert len(lines) == 6
    assert "POST /mcp tools/list | 200" in lines[0]
    assert "tools/call lookup query=A B" in lines[1] and "... | 1/3 items | 200" in lines[1]
    assert "tools/call lookup | tool error | 200" in lines[2]
    assert "resources/read oomp-project://docs/agent" in lines[3]
    assert "/api/tools/lookup query=accelerometer | 1/3 items | 200" in lines[4]
    assert "GET /health | 403" in lines[5]
    assert all(line.endswith(" ms") and len(line.splitlines()) == 1 for line in lines)
    assert "private response" not in str(lines) and "secret" not in str(lines)


def test_stdio_summary(caplog):
    caplog.set_level(logging.INFO, logger=logger.name)
    ctx = SimpleNamespace(request=None, method="tools/call", params={
        "name": "get_board_image", "arguments": {"identifier": "6afc22", "layer": "F.Cu", "token": "secret"},
        "_meta": {"key": "secret"},
    })

    async def call_next(context):
        return {"content": [{"type": "image", "data": "private response"}]}

    assert asyncio.run(log_mcp(ctx, call_next))["content"][0]["data"] == "private response"
    assert "tools/call get_board_image identifier=6afc22 layer=F.Cu | ok" in caplog.text
    assert "secret" not in caplog.text and "private response" not in caplog.text

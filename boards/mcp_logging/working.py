"""One short access line per HTTP exchange or stdio MCP message."""
import logging
from time import perf_counter


logger = logging.getLogger("oomp.requests")

# Only include board selectors and search options. Never dump arbitrary params,
# headers, metadata, error messages or result bodies into the terminal.
FIELDS = set("""
    identifier identifiers board board_a board_b block block_a block_b query
    board_type component net net_query layer layers generate_layers reference
    sheet pin unit span span_mm region_mm from_ref from_pad to_ref to_pad pattern functions
    category part status header_type group_by vendor view kind complexity owner
    schematic_symbol schematic_net schematic_pin has_schematic current_only sort
    min_layers max_layers min_components max_components min_vias max_vias
    min_trace_mm max_trace_mm min_sheets min_symbols max_symbols schematic
    generate_schematic matched differences_only offset limit
""".split())


def short(value, length=48):
    if isinstance(value, list):
        values = [short(item) if isinstance(item, (str, int, float)) else "?" for item in value[:4]]
        value = ",".join(values) + (",..." if len(value) > 4 else "")
    if not isinstance(value, (str, int, float, bool)):
        return "?"
    text = " ".join(str(value).replace("oomp_project_github_", "").split())
    text = "".join(c for c in text if c.isprintable())
    return text if len(text) <= length else text[:length-3] + "..."


def arguments(values):
    if not isinstance(values, dict):
        return ""
    return short(" ".join(f"{key}={short(value)}" for key, value in values.items()
                          if key in FIELDS), 108)


def resource(uri):
    if isinstance(uri, str) and uri.startswith("oomp-project://"):
        return short(uri.split("?", 1)[0].split("#", 1)[0], 96)
    return ""


def item_count(data):
    if isinstance(data, dict) and isinstance(data.get("items"), list):
        total = data.get("total")
        size = len(data["items"])
        if isinstance(total, int) and total != size:
            return f"{size}/{total} items"
        return "1 item" if size == 1 else f"{size} items"
    return ""


async def log_mcp(ctx, call_next):
    """Use the SDK's parsed message and tool status, including errors over HTTP 200."""
    start = perf_counter()
    params = ctx.params or {}
    detail = short(ctx.method)
    if ctx.method in ("tools/call", "prompts/get"):
        detail += f" {short(params.get('name'))} {arguments(params.get('arguments'))}"
    elif ctx.method == "resources/read":
        detail += " " + resource(params.get("uri"))
    elif ctx.method == "initialize":
        detail += " " + short(params.get("protocolVersion"))

    outcome = "MCP error"
    try:
        result = await call_next(ctx)
        # The MCP runner serializes the handler result before returning it.
        reply = result or {}
        outcome = "tool error" if reply.get("isError") else item_count(reply.get("structuredContent"))
        return result
    finally:
        if ctx.request is not None:
            ctx.request.scope["oomp.detail"] = detail.strip()
            ctx.request.scope["oomp.outcome"] = outcome
        else:
            logger.info("MCP %s | %s | %.0f ms", detail.strip(), outcome or "ok", (perf_counter()-start)*1000)


def log_http(app):
    """Log on completion so streamed responses have a final tool outcome."""
    async def logged(scope, receive, send):
        if scope["type"] != "http":
            return await app(scope, receive, send)
        start = perf_counter()
        status = 500

        async def observe(message):
            nonlocal status
            if message["type"] == "http.response.start":
                status = message["status"]
            await send(message)

        try:
            return await app(scope, receive, observe)
        finally:
            client = scope.get("client")
            path = short(scope["path"], 112)
            detail = scope.get("oomp.detail", "")
            outcome = scope.get("oomp.outcome", "")
            summary = " | ".join(filter(None, [f"{path} {detail}".strip(), outcome, str(status)]))
            logger.info("%s %s %s | %.0f ms", client[0] if client else "-",
                        scope["method"], summary, (perf_counter()-start)*1000)
    return logged

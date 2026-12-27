from mcp_server.catalog.working import definition, resolve
from mcp_server.storage.working import page


def working(identifier: str, reference: str="", query: str="", matched: bool|None=None,
            offset: int=0, limit: int=30) -> dict:
    """Inspect CAD footprint inventory and accepted OOMP links. Candidates are unverified. Filter by exact reference, text, or matched status."""
    key = resolve(identifier)["id"]
    cad = definition(key).get("cad",{})
    rows = []
    for c in cad.get("components",[]):
        if reference and str(c["reference"]).casefold()!=reference.casefold():
            continue
        if query and not any(query.casefold() in str(v).casefold() for v in c.values() if v):
            continue
        if matched is not None and bool(c.get("oomp_id"))!=matched:
            continue
        rows.append(dict(c,url="https://oom.lt/"+c["oomp_id"] if c.get("oomp_id") else None))
    return dict(id=key,match_source=cad.get("match_source"),**page(rows,offset,limit))

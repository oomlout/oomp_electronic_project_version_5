"""Read-only Streamable HTTP tools with an immutable request/response cache."""
import gzip
import hashlib
import json
from pathlib import Path
import sqlite3
import time
from urllib.parse import urlparse

import requests
from jsonschema import Draft202012Validator
from dataset_generator.protocol import compact

PART="oomp"
BOARD="oomp_project"
KI="kipilot"
URLS={PART:"http://oompmcp.bv:8899/mcp",BOARD:"http://oompprojectmcp.bv:8900/mcp"}
ALLOW={
    PART:set("catalog_summary search_components search_parameters compare_components get_component get_pinout get_kicad_assets verify_kicad list_evidence where_used".split()),
    BOARD:set("catalog_summary search_boards get_board get_components get_connections get_routing get_net_route get_schematic_circuit get_board_image get_pinout compare_schematic_pcb measure_route".split())
}
HERE=Path(__file__).parent


class NoRecord(Exception):
    """The MCP server returned an explicit tool-level error."""


def key(obj):
    return hashlib.sha256(compact(obj).encode()).hexdigest()


class Evidence:
    def __init__(self,path,offline=False,urls=None):
        self.path=Path(path).resolve()
        self.offline=offline
        self.urls=urls or URLS
        self.validators={}
        self.hits=self.calls=self.serial=0
        self.session=requests.Session()
        self.session.trust_env=False
        self.session.headers.update(Accept="application/json, text/event-stream")
        if offline:
            self.db=sqlite3.connect(self.path.as_uri()+"?mode=ro",uri=True)
        else:
            self.path.parent.mkdir(parents=True,exist_ok=True)
            self.db=sqlite3.connect(self.path)
            self.db.execute("create table if not exists replies (id text primary key, request text, content blob, checksum text)")
            self.db.commit()
        self.initialized=set()

    def __enter__(self):
        return self

    def __exit__(self,*exc):
        self.db.commit()
        self.db.close()
        self.session.close()

    def rpc(self,server,method,params):
        url=self.urls[server]
        if urlparse(url).scheme not in ("http","https"):
            raise ValueError("Expected an HTTP MCP URL")
        notification=method.startswith("notifications/")
        self.serial+=1
        body=dict(jsonrpc="2.0",method=method,params=params)
        if not notification:
            body["id"]=self.serial
        for retry in range(3):
            try:
                r=self.session.post(url,json=body,allow_redirects=False,timeout=(8,75))
                r.raise_for_status()
                break
            except requests.RequestException:
                if retry==2:
                    raise
                time.sleep(1+retry)
        if notification:
            return
        if "text/event-stream" in r.headers.get("content-type",""):
            messages=[json.loads(line[5:]) for line in r.content.decode("utf8").splitlines() if line.startswith("data:")]
        else:
            messages=[r.json()]
        result=next((m for m in messages if m.get("id")==self.serial),{})
        if "result" not in result:
            raise RuntimeError(f"{server} {method}: {str(result)[:250]}")
        return result["result"]

    def read(self,server,tool,args):
        if server not in ALLOW or (tool!="tools/list" and tool not in ALLOW[server]):
            raise ValueError("Not an evidence tool: "+tool)
        if server==BOARD and (args.get("generate_layers") or args.get("generate_schematic")):
            raise ValueError("Refusing asset generation in evidence search")
        req=[server,tool,args]
        uid=key(req)
        found=self.db.execute("select content,checksum from replies where id=?",(uid,)).fetchone()
        if found:
            self.hits+=1
            raw=gzip.decompress(found[0])
            if hashlib.sha256(raw).hexdigest()!=found[1]:
                raise ValueError("Damaged snapshot "+uid)
            saved=json.loads(raw)
            if "_tool_error" in saved:
                raise NoRecord(saved["_tool_error"])
            return saved
        if self.offline:
            raise RuntimeError(f"Offline cache misses {server}/{tool} {args}")
        if server not in self.initialized:
            info=self.rpc(server,"initialize",dict(protocolVersion="2025-06-18",capabilities={},
                clientInfo=dict(name="kicad_with_oomp",version="1")))
            self.rpc(server,"notifications/initialized",{})
            if "tools" not in info["capabilities"]:
                raise ValueError(server)
            self.initialized.add(server)
            print("Connected",server,info["serverInfo"],flush=True)
        if tool=="tools/list":
            result=self.rpc(server,tool,{})["tools"]
        else:
            self.validators[server+"__"+tool].validate(args)
            reply=self.rpc(server,"tools/call",dict(name=tool,arguments=args))
            if reply.get("isError"):
                result={"_tool_error":f"{server}/{tool} {args}: {str(reply.get('content'))[:200]}"}
            elif tool=="get_board_image":
                img=next(b for b in reply["content"] if b["type"]=="image")
                if img["mimeType"]!="image/png":
                    raise ValueError("Expected board PNG")
                result={"png":img["data"]}
            else:
                result=reply.get("structuredContent")
                if not isinstance(result,dict):
                    raise ValueError(f"{server}/{tool} did not return structured content")
        raw=compact(result).encode()
        self.db.execute("insert into replies values (?,?,?,?)",
                        (uid,compact(req),gzip.compress(raw,compresslevel=3,mtime=0),hashlib.sha256(raw).hexdigest()))
        self.calls+=1
        if self.calls%40==0:
            self.db.commit()
        if "_tool_error" in result:
            raise NoRecord(result["_tool_error"])
        # Keep iteration order identical between the first capture and offline replay.
        return json.loads(raw)

    def tools(self,base):
        bank={}
        for server in ALLOW:
            for t in self.read(server,"tools/list",{}):
                if t["name"] not in ALLOW[server]:
                    continue
                name=server+"__"+t["name"]
                bank[name]=dict(type="function",function=dict(name=name,description=t["description"],parameters=t["inputSchema"]))
            missing=ALLOW[server]-{n.split("__",1)[1] for n in bank if n.startswith(server+"__")}
            if missing:
                raise RuntimeError(f"Missing tools on {server}: {missing}")
        for path in (base/"kipilot/tools.json",HERE/"kipilot_extra.json"):
            for t in json.loads(path.read_bytes()):
                fn=t["function"]
                fn["name"]=KI+"__"+fn["name"]
                bank[fn["name"]]=t
        self.validators={name:Draft202012Validator(t["function"]["parameters"]) for name,t in bank.items()}
        return bank

    def get(self,server,tool,**args):
        return self.read(server,tool,args)

    def pages(self,server,tool,**args):
        offset=0
        while True:
            query=dict(args,limit=50,offset=offset)
            result=self.read(server,tool,query)
            yield query,result
            after=result["next_offset"]
            if after is None:
                break
            if after<=offset:
                raise ValueError("Non-increasing cursor")
            offset=after

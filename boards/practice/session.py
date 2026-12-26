"""KiPilot stdio client scoped to a fresh, private KiCad API server."""
import json
import os
from pathlib import Path
import queue
import shutil
import subprocess
import tempfile
import threading
import time

ROOT = Path(__file__).resolve().parents[2]
SCRATCH = ROOT / "data_not_in_git" / "practice"
CLI = Path(os.getenv("KICAD_CLI", r"C:\Program Files\KiCad\10.99\bin\kicad-cli.exe"))
HIDDEN = getattr(subprocess, "CREATE_NO_WINDOW", 0)


class Session:
    def __init__(self, blank_board=None):
        SCRATCH.mkdir(parents=True,exist_ok=True)
        self.root = Path(tempfile.mkdtemp(prefix="lab-",dir=SCRATCH)).resolve()
        self.socket = str(self.root/"lab.sock")
        self.inbox = queue.Queue()
        self.server = self.client = None
        self.index = 0
        self.verified = False
        self.history = []
        self.blank_board = blank_board

    def __enter__(self):
        try:
            self.start()
            return self
        except BaseException:
            self.__exit__()
            raise

    def start(self):
        exe, = (ROOT/"data_not_in_git/kipilot-mcp/win64").glob("*/kipilot-mcp.exe")
        env = dict(os.environ)
        for k in ("KICAD_API_TOKEN","KICAD_API_SOCKET","KIPILOT_ENABLE_MUTATIONS"):
            env.pop(k,None)
        self.logs=(self.root/"console.log").open("wb")
        cmd = [CLI,"api-server","--socket",self.socket]
        if self.blank_board:
            source = self.blank_board.resolve()
            if not source.is_relative_to(SCRATCH.resolve()) or source.name!="Practice.kicad_pcb":
                raise ValueError("Only a scratch board may be copied")
            self.board = self.root/(self.root.name+".kicad_pcb")
            shutil.copyfile(source,self.board)
            self.socket = str(self.root/"kicad/api.sock")
            env.update(TEMP=str(self.root),TMP=str(self.root))
            cmd=[CLI.with_name("pcbnew.exe"),self.board]
        self.server=subprocess.Popen(cmd,cwd=self.root,env=env,
            stdout=self.logs,stderr=self.logs,creationflags=0 if self.blank_board else HIDDEN)
        if self.blank_board:
            for _ in range(40):
                if self.socket in os.listdir("\\\\.\\pipe\\"):
                    break
                time.sleep(.25)
            else:
                raise RuntimeError("No isolated PCB Editor pipe")
            time.sleep(3)
        env.update(KICAD_API_SOCKET="ipc://"+self.socket,KIPILOT_ENABLE_MUTATIONS="1")
        self.client=subprocess.Popen([exe],cwd=self.root,env=env,stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,stderr=self.logs,creationflags=HIDDEN)
        def read():
            for line in self.client.stdout:
                self.inbox.put(line)
            self.inbox.put(None)
        threading.Thread(target=read,daemon=True).start()
        self.rpc("initialize",dict(protocolVersion="2025-06-18",capabilities={},
            clientInfo=dict(name="oomp-lab",version="1")))
        self.rpc("notifications/initialized",{},False)
        self.tools={t["name"]:t for t in self.rpc("tools/list",{})["tools"]}
        for _ in range(18 if self.blank_board else 3):
            ping=self.call("ping_kicad")
            if ping.get("ok"):
                break
            time.sleep(.5)
        if not ping.get("ok") or ping.get("socket_path")!="ipc://"+self.socket:
            raise RuntimeError("Private IPC endpoint not confirmed: "+str(ping)[:240])
        self.verified=True
        if self.blank_board:
            self.check_board()

    def check_board(self):
        current = self.call("kicad_list_open_documents",document_types=[3])
        docs = current.get("documents",[])
        if (len(docs)!=1 or docs[0].get("board_filename")!=self.board.name
                or Path(docs[0].get("project",{}).get("path","")).resolve()!=self.root):
            raise RuntimeError("Private PCB not identified: "+str(current)[:300])

    def rpc(self,method,params,expect=True):
        self.index+=1
        request=dict(jsonrpc="2.0",method=method,params=params)
        if expect:
            request["id"]=self.index
        self.client.stdin.write((json.dumps(request)+"\n").encode())
        self.client.stdin.flush()
        while expect:
            line=self.inbox.get(timeout=45)
            if not line:
                raise RuntimeError("KiPilot exited. See "+str(self.root/"console.log"))
            msg=json.loads(line)
            if msg.get("id")==self.index:
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return msg["result"]

    def call(self,name,**args):
        if self.server.poll() is not None or (not self.verified and name!="ping_kicad"):
            raise RuntimeError("No isolated server")
        if self.blank_board and name not in ("ping_kicad","kicad_list_open_documents"):
            self.check_board()
        for key in ("path","output_file","output_path","output_dir","netlist_path"):
            if key in args and not Path(args[key]).resolve().is_relative_to(self.root):
                raise ValueError("Outside the current practice project")
        result=self.rpc("tools/call",dict(name=name,arguments=args))
        if "structuredContent" in result:
            data=result["structuredContent"]
        else:
            raw=result["content"][0]["text"]
            try:
                data=json.loads(raw)
            except ValueError:
                data=dict(ok=False,message=raw)
        self.history.append(dict(tool=name,arguments=args,result=data))
        return data

    def __exit__(self,*exc):
        if self.client:
            self.client.stdin.close()
            try:
                self.client.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.client.kill()
                self.client.wait()
        if self.server and self.server.poll() is None:
            self.server.terminate()
            self.server.wait(timeout=10)
        if hasattr(self,"logs"):
            self.logs.close()

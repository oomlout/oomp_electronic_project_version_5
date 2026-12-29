"""Visible, synchronous board-only sync. Receipts advance only after successful push."""
from pathlib import Path
import subprocess
import time

from boards.ingestion.expansion.sync import SCRIPT,busy
from boards.functional_blocks.catalogue.ledger.working import put
from boards.ingestion.collect.catalogue import load
from kicad_agents.work_queue import queue_lock

INTERVAL=100


def launch(root,board_list,stop):
    startup=subprocess.STARTUPINFO()
    startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    startup.wShowWindow=1
    return subprocess.run(['powershell.exe','-NoProfile','-ExecutionPolicy','Bypass',
        '-File',str(root/SCRIPT),'-BoardList',str(board_list),'-StopFile',str(stop)],
        cwd=root,creationflags=subprocess.CREATE_NEW_CONSOLE,startupinfo=startup).returncode


class Sync:
    def __init__(self,root,area,log,check=busy,run=launch):
        self.root,self.area,self.log=Path(root),Path(area),log
        self.check,self.run=check,run
        self.receipt=area/'synced.json'
        self.sent=load(self.receipt) if self.receipt.exists() else {}
        self.todo={}
        self.last_attempt=0

    def add(self,row):
        if row['status']!='ok' or not row.get('sync'):return
        key=row['id']
        if self.sent.get(key)!=row['finished']:self.todo[key]=row['finished']

    def flush(self,stop,*,final=False):
        if not final and (len(self.todo)<INTERVAL or (self.last_attempt and time.monotonic()-self.last_attempt<60)):
            return
        while self.todo and (final or len(self.todo)>=INTERVAL):
            if stop.exists():return
            try:
                with queue_lock(self.area.parent/'sync'):
                    if self.check(self.root):
                        self.log('    Git already active or unavailable. Sync remains pending.')
                        self.last_attempt=time.monotonic()
                        return
                    names=list(self.todo)[:INTERVAL]
                    board_list=self.area/'sync_boards.txt'
                    put(board_list,''.join(key+'\n' for key in names))
                    self.log(f'    Syncing {len(names)} boards to origin/main in PowerShell.')
                    code=self.run(self.root,board_list,stop)
                    if code:raise RuntimeError(f'PowerShell exited {code}')
                    receipt={**self.sent,**{key:self.todo[key] for key in names}}
                    put(self.receipt,receipt)
                    self.sent=receipt
                    for key in names:del self.todo[key]
                    self.last_attempt=0
                    self.log(f'    Git sync succeeded. {len(self.sent):,} distinct boards synced for {self.area.name}.')
            except (RuntimeError,OSError,subprocess.SubprocessError) as exc:
                self.last_attempt=time.monotonic()
                self.log(f'    Sync pending after error: {exc}')
                return

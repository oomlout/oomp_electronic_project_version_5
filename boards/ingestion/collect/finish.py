"""Reconcile exact duplicates, reviewed pinout variants and next actions on holds."""
from collections import Counter
import json
import re

from boards.functional_blocks.catalogue.ledger.working import put
from kicad_agents.work_queue import queue_lock
from .catalogue import D, SITE, P, require, tree, inventory, adapter_key
from .working import restore,snapshot
from .transfer import event,utc
from .additional import decision,repair,Reader


def category(reason):
    for pattern,name in [
        (r'cache|\.lib\b','Legacy symbol cache'),
        (r'pair|alternate basenames','Missing or mismatched source pair'),
        (r'file count or case conflict','File count or case conflict'),
        (r'missing primary sheet','Sheet paths or project roots'),
        (r'^(?:ValueError )?(?:Ambiguous revision family|Archived revision family|Already in live catalogue)','Revision or identity'),
        (r'legacy (hierarchy|sheet)|unsupported (?:legacy source|sheet) version','Legacy sheet hierarchy or version'),
        (r'missing pinned dependency','Missing dependency'),
        (r'no symbol|embedded|symbol bank|footprint','Embedded library evidence'),
        (r'legacy project','Missing legacy project'),
        (r'sheet|hierarch','Sheet paths or project roots'),
        (r'file count|budget|too large|size','Source packet limits'),
        (r'http|timeout|connection|ssl','Transfer or upstream availability'),
        (r'unsafe|redirected|case conflict','Path safety')]:
        if re.search(pattern,reason,re.I):return name
    return 'Other source checks'


def reconcile():
    rows=inventory()
    ledger,index=restore()
    require(set(ledger)=={v['key'] for v in rows},'Finish the remaining phase first')
    reader=Reader()
    reviewed=Counter()
    for v in rows:
        old=ledger[v['key']]
        if old['status']!='deferred':continue
        if old.get('reconciled') and old.get('repair_group')==category(old['reason']):continue
        if (SITE/'stop').exists():raise InterruptedError('Intake paused')
        r=dict(old)
        name=P(v['path'])
        pcb=str(name if name.suffix=='.brd' else name.with_suffix('.kicad_pcb'))
        source=tree(v['repository'],v['revision_sha'])
        blob=source.get(pcb,[None])[0]
        if blob and 'blob:'+blob in index:
            r.update(status='duplicate',reason='blob:'+blob,existing=index['blob:'+blob])
            r.pop('action',None)
        elif (adapter_key(v['repository'],name.with_suffix('')) and
              v['revision_sha']=='ed94ef7fd95a42cfdcdaf5e5da1dcdd709122763' and
              old['reason'].startswith('Ambiguous revision family')):
            r=decision(v,None,index,reader)
            r['review']='Glider README Screen Adapters and screen list, separate pinned folder and CAD pair'
            r['seconds']+=old.get('seconds',0)
            print(r['rank'],r['status'],r.get('id',''),r.get('reason',''),flush=True)
        if r['status']=='deferred':
            r['repair_group']=category(r['reason'])
            r['action']=repair(r['reason'])
            if r['repair_group']=='Embedded library evidence':
                r['action']='Check for populated CAD or obtain original local symbol and footprint libraries'
            if r['repair_group']=='Missing legacy project':
                r['action']='Locate upstream project settings for this exact legacy pair'
            if r['repair_group']=='Source packet limits':
                r['action']='Review required dependencies and file size before expanding the packet limit'
            if r['repair_group']=='File count or case conflict':
                r['action']='Check for case-folded path collisions and the 64-file source packet limit'
            if r['repair_group']=='Legacy sheet hierarchy or version':
                r['action']='Verify supported Eeschema version, child path mappings and the symbol cache'
            if r['repair_group']=='Sheet paths or project roots':
                r['action']='Check the project root list and primary sheet name against upstream filenames'
        r.update(utc=utc(),reconciled=True)
        event(r)
        ledger[v['key']]=r
        reviewed[r['status']]+=1
        if sum(reviewed.values())%25==0:snapshot(ledger,len(rows),'remaining')
    snapshot(ledger,len(rows),'remaining')
    put(SITE/'repairs.json',Counter(r['repair_group'] for r in ledger.values() if r['status']=='deferred'))
    put(SITE/'duplicates.jsonl',''.join(json.dumps(r)+'\n'for r in ledger.values() if r['status']=='duplicate'))
    print('Reviewed',reviewed,flush=True)


if __name__=='__main__':
    with queue_lock(SITE),queue_lock(D/'supervisor'),queue_lock(D/'maintenance'),queue_lock(D/'acquisition'):
        reconcile()

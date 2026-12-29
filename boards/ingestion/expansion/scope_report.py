"""Build a traceable review list for the original hardware-scope holds."""
from .inventory import D,put,all_rows,receipt
from collections import Counter
import json
from urllib.parse import quote
from datetime import datetime,timezone

def report():
    folder=D/'scope_review'
    leads=json.loads((folder/'leads.json').read_bytes())
    ledger=json.loads((D/'ledger.json').read_bytes())
    rows=all_rows()
    results=[]
    for z in leads:
        raw=rows[z['i']-1]
        if (z['key'],z['revision'],z['design'])!=(raw['key'],raw['revision_sha'],raw['path']):
            raise ValueError('Changed scope lead')
        v=receipt(raw)
        file=v['key']+'.json'
        identity=D/'identity'/file
        proof=json.loads(identity.read_bytes()).get('hardware_evidence') if identity.exists() else None
        if proof and proof['commit']!=z['revision']:raise ValueError('Changed notice pin')
        if v.get('decision')=='local analysis' and proof:status='Reopened for local checks'
        elif v.get('decision')=='local analysis':status='Public CAD intake'
        elif v.get('error')!=z['reason']:status='Different blocker'
        else:status='Scope unresolved'
        detail=folder/'multiline'/file
        if not detail.exists():detail=folder/'deeper'/file
        progress=ledger.get(z['key'],{}).get('status','queued')
        if progress=='hold' and v.get('decision')=='local analysis' and ledger[z['key']].get('stage')!='eligibility':
            progress='queued for recheck'
        results.append(dict(rank=z['i'],key=z['key'],repository=z['repo'],path=z['design'],revision=z['revision'],
                            original=z['reason'],state=status,scope=proof,reason=v.get('error',''),
                            analysis=progress,
                            original_observations=z['evidence'],deeper=json.loads(detail.read_bytes()) if detail.exists() else None))
    counts=Counter(r['state'] for r in results)
    stamp=datetime.now(timezone.utc).isoformat()
    out=['# Hardware scope review','',stamp,'',f"Snapshot of {len(results)} intake records flagged by the licence scan. {counts['Reopened for local checks']} now have positive scope evidence and were reopened for local checks. {counts['Public CAD intake']} qualified on public GitHub CAD. {counts['Scope unresolved']} still await intake review. {counts['Different blocker']} have a different blocker.",'',
         'The intake decision and latest build status are separate. A reopened project can still be waiting for analysis or have CAD failures. Publication requires a separate attribution and terms review. [All checks, observations, source URLs, line numbers, hashes and unresolved cases](hardware_scope.json).','',
         '## Cases to keep separate','',
         '- A software licence alone can leave the CAD scope unresolved. Retain separate software, documentation, library and hardware conditions.',
         '- An Eagle installer restriction applies to the tool when explicitly stated. Check the design for a separate hardware notice.',
         '- Preserve competing statements for manual review. For example, the PowerRegulator28V README cites TAPR but the included text is CC BY-SA.',
         '- Repeated boards must still pass duplicate checks. A shared licence finding cannot validate an alternative layout.','',
         '## Remaining intake blockers','','| Rank | Project | Finding |','|---:|---|---|',*[f"| {r['rank']} | {r['repository']} | {r['reason'].replace('|','/')} |" for r in results if r['state']=='Different blocker'],'','## Reviewed changes','','| Rank | Board | Evidence | Last build state |','|---:|---|---|---|']
    for r in results:
        if r['state']=='Scope unresolved':continue
        proof=r['scope']
        label=r['repository']+'/'+r['path'].split('/')[-1]
        base=f"https://github.com/{r['repository']}/blob/{r['revision']}/"
        source=base+quote(r['path'])
        why=r['reason'] or r['state']
        if proof:
            url=proof['url'].replace('https://raw.githubusercontent.com/'+r['repository']+'/', 'https://github.com/'+r['repository']+'/blob/')+'#L'+str(proof['line'])
            why=f"[{proof['licence']}]({url})"
        out.append(f"| {r['rank']} | [{label}]({source}) | {why} | {r['analysis']} |")
    out+=['','## Remaining scope questions','','| Original reason | Count |','|---|---:|']
    out.extend(f'| {why} | {number} |' for why,number in Counter(r['original'] for r in results if r['state']=='Scope unresolved').most_common())
    put(D/'reports/hardware_scope.json',dict(utc=stamp,counts=dict(counts),records=results))
    put(D/'reports/hardware_scope.md','\n'.join(out)+'\n')
    print(counts)
if __name__=='__main__':report()


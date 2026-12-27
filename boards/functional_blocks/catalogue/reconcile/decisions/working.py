"""One actionable local register. Retain the definitive diagnostics on each board."""
from collections import defaultdict
from ...ledger.working import D,base,check,load,put


def decision(item,diagnostics):
    k=item['short']
    reason=item.get('reason') or ''
    if item['status']=='blocked':
        return 'Restore the missing inputs or resolve the build failure',reason
    if item.get('wave')=='R':
        d=diagnostics[k]
        if d['evidence_kind']=='prototyping':
            return 'Supply matching source files, symbols or outlines','Confirm whether there is a circuit schematic or only a prototyping via field. '+d['observation']
        return 'Supply matching source files, symbols or outlines',d['next_action']+' '+d['observation']
    data=load(base(item)/'analysis/functional_blocks.yaml')
    question=data.get('review_required','')
    if question.startswith('Confirm functional roles, device identity'):
        question=''
    details=list(dict.fromkeys([v.strip() for v in reason.split(' | ') if v.strip()]))
    text=' '.join(([question] if question and question not in details else [])+details)
    if 'binary eagle' in text.lower():
        return 'Supply an XML export from the original Eagle project',text
    if any(s in text.lower() for s in ('terminal difference','missing pad ','split or absent net','unexpected copper',
           'unassigned copper','without schematic','unassigned alphabet','missing board outline','original layer 20',
           'conflicting copper','converted edge','outside the original','disagreement at','unassigned pad')):
        return 'Resolve the schematic, copper or outline discrepancy',text
    return 'Confirm the fitted part, assembly option or circuit intent',text


def write(items):
    grouped=defaultdict(list)
    diagnostics=load(D/'repair/diagnostic.json')
    for item in items:
        if item['status'] not in ('partial','blocked'):
            continue
        group,action=decision(item,diagnostics)
        check(action.strip(),'missing decision '+item['short'])
        grouped[group].append((item,action))
    lines=['# Open decisions','',
        'Each row identifies the evidence needed to revisit one board. The first link opens the board and the second opens its detailed record. '
        'The [full inventory](boards.csv) preserves every recorded reason. '
        'Candidate part matches in the [component list](missing_components.csv) still need verification.','']
    for group,rows in sorted(grouped.items(),key=lambda x:-len(x[1])):
        lines+=['## '+group+' ('+str(len(rows))+')','',
                '| Board | Wave | Evidence needed |','|---|---|---|']
        for item,action in rows:
            path='../../../../../parts/'+item['project_id']+'/'
            detail=' '.join(action.split()).replace('|','&#124;').replace('<','&lt;').replace('>','&gt;')
            if len(detail)>360:
                detail=detail[:357].rsplit(' ',1)[0]+'…'
            target=path+'oomp_normalized/analysis/functional_blocks.yaml' if item['status']=='partial' else '../dashboard.md'
            lines.append(f"| [{item['short']}]({path}README.md) | [{item['wave']}]({target}) | {detail} |")
        lines.append('')
    put(D/'reconciliation/decisions.md','\n'.join(lines)+'\n')
    return {group:len(rows) for group,rows in grouped.items()}

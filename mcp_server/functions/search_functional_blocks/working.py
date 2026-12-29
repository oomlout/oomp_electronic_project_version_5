"""Read the locally published block index without starting CAD tools."""
import json, csv
from functools import lru_cache
from mcp_server.storage.working import ROOT


@lru_cache(maxsize=2)
def _shard(path,mtime,size):
    return json.loads(path.read_bytes())


@lru_cache(maxsize=1)
def _project_ids(path,mtime,size):
    with path.open(encoding='utf-8-sig',newline='') as source:
        return {row['project_id']:row['short'] for row in csv.DictReader(source)}


@lru_cache(maxsize=1)
def _decisions(path,mtime,size):
    with path.open(encoding='utf-8-sig',newline='') as source:
        result={}
        for row in csv.DictReader(source):
            phase=row['status']
            if phase=='complete' and row['stage']!='reviewed':
                phase='staged'
            result[row['short']]=dict(project_id=row['project_id'],status=phase,
                reason=row['reason'][:480],wave=row['wave'],batch=row['batch'])
        return result


@lru_cache(maxsize=1)
def _headers(path,mtime,size):
    mapped={}
    for short,record in json.loads(path.read_bytes()).items():
        for item in record['items']:
            mapped.setdefault((record['project_id'],item['block']),[]).append(item)
    return mapped


def working(query: str="", board: str="", pattern: str="", category: str="",
            part: str="", offset: int=0, limit: int=10, status: str="", header_type: str="") -> dict:
    """Find published circuit examples by words, board ID, pattern prefix, role category, function ID or legacy design ID.
    Use functional_block and example_path to find the parent and its numbered example.
    Pass board and block to get_board_blocks for pins or compare_functional_blocks for differences.
    Returns references, nets, layout, analysis path and catalogue_status. Filter status by complete,
    partial, staged or pilot. board_review can report non-electrical or blocked even with no blocks.
    Set header_type to an exact function such as i2c, spi, uart, supply_control, gpio or unresolved.
    Header functions include contact-level evidence links. One physical header can expose multiple buses.
    Catalogue approval concerns CAD only. The review field records the initial generation stage.
    """
    if offset<0 or not 1<=limit<=50:
        raise ValueError("Use offset >= 0 and limit 1 to 50")
    rows=json.loads((ROOT/'report/functional_blocks/block_search.json').read_bytes())
    catalogue=ROOT/'report/functional_blocks/harvest/catalogue/search.json'
    progress=catalogue.parent/'progress.csv'
    header_index=catalogue.parent/'headers/manifest.json'
    functions={}
    if header_index.exists():
        stat=header_index.stat()
        functions=_headers(header_index,stat.st_mtime_ns,stat.st_size)
    decisions={}
    if progress.exists():
        stat=progress.stat()
        decisions=_decisions(progress,stat.st_mtime_ns,stat.st_size)
    pilots={r['board']:dict(project_id=r['project'],status='pilot') for r in rows}
    key=board
    if board and len(board)>6:
        queue=catalogue.parent/'queue.csv'
        if queue.exists():
            info=queue.stat()
            key=_project_ids(queue,info.st_mtime_ns,info.st_size).get(board,'')
    if key and len(key)==6 and key.isalnum():
        per_board=catalogue.parent/'search'/(key+'.json')
        if per_board.exists():
            catalogue=per_board
    if catalogue.exists():
        stat=catalogue.stat()
        rows.extend(_shard(catalogue,stat.st_mtime_ns,stat.st_size))
    registry=ROOT/'config/functional_blocks/example_numbers.json'
    aliases={}
    if registry.is_file():
        info=registry.stat()
        aliases=_shard(registry,info.st_mtime_ns,info.st_size)
    from boards.functional_blocks.mcp.working import catalogue as patterns, pattern_prefix, pattern_boards
    current = patterns()[0] if (ROOT/'report/functional_blocks/squares/index.js').is_file() else {}
    prefix = pattern_prefix(pattern)
    selected_boards = pattern_boards(current, prefix) if current and prefix else None
    retired = ROOT / 'config/functional_blocks/retired_block_examples.json'
    if part and retired.exists():
        previous = part.removeprefix("parts/").removesuffix("/README.md")
        part = json.loads(retired.read_bytes()).get(previous, part)
    matches=[]
    tokens=query.casefold().split()
    selected=decisions.get(key) or pilots.get(board)
    if board and not selected:
        selected=next((s for s in pilots.values() if s['project_id']==board),None)
    if selected and board not in (key,selected['project_id']):
        selected=None
    for row in rows:
        if board and board not in (row['board'],row['project']):
            continue
        address=aliases.get(row['part'])
        if address:
            family,_,example=address.split('/')
            row=dict(row,functional_block=family,example=example,
                     example_path='parts/'+address+'/README.md')
        if part and part not in (row['part'],row.get('functional_block'),address,row.get('example_path')):
            continue
        if category and row['category']!=category.lower():
            continue
        pattern_record = current.get(row['board'])
        if pattern_record:
            row=dict(row,pattern=pattern_record['pattern'],recorded_pattern=pattern_record['recorded_pattern'])
        if selected_boards is not None and row['board'] not in selected_boards:
            continue
        if not current and prefix and not (row.get("pattern") or "").startswith(prefix):
            continue
        info=decisions.get(row['board']) or pilots.get(row['board'])
        phase=info['status'] if info and info['project_id']==row['project'] else 'unverified'
        if status and phase!=status.lower():
            continue
        headers=functions.get((row['project'],row['block']),[])
        if header_type and not any(header_type.lower() in h['types'] for h in headers):
            continue
        if headers:
            row=dict(row,headers=headers,header_evidence='parts/'+row['project']+'/oomp_normalized/analysis/header_functions.yaml')
        if tokens:
            text=' '.join(str(v) for v in row.values()).casefold()
            if not all(term in text for term in tokens):
                continue
        matches.append((row,phase))
    return dict(total=len(matches),offset=offset,next_offset=offset+limit if offset+limit<len(matches) else None,
            items=[dict(row,catalogue_status=phase)
            for row,phase in matches[offset:offset+limit]],board_review=selected)

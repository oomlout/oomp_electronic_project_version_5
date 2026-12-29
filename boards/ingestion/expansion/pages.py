"""Build the additional local project, function and pattern navigation branches."""
from .indexes import D,ROOT,LIVE,json,put
from boards.functional_blocks.examples import working as examples
from boards.functional_blocks.examples.navigation import navigation
from boards.functional_blocks.pattern_examples import working as patterns
from boards.functional_blocks.patterns.working import records
from boards.functional_blocks.circuits.working import published
from boards.functional_blocks.catalogue.ledger.working import load
from kicad_agents.work_queue import queue_lock
from xml.etree import ElementTree as ET

def staged_rules():
    # Check the original examples against the real source and MCP paths.
    import sys,subprocess
    code='from boards.functional_blocks.patterns.working import records; import json; print(json.dumps(records()))'
    result=subprocess.run([sys.executable,'-B','-c',code],cwd=LIVE,check=True,stdout=subprocess.PIPE,timeout=180)
    rules=json.loads(result.stdout)
    members,children,direct=patterns.tree()
    for rule in rules.values():
        path=tuple(rule[f'taxonomy_{i}'] for i in range(1,16) if rule.get(f'taxonomy_{i}'))
        if not members.get(path):raise ValueError(path)
        rule.update(children=sorted('_'.join(p) for p in children[path]),board_count=len(members[path]),example_count=len(direct[path]))
    return rules


def publish(verify=False):
    projects=load(D/'mcp_checks.json')
    data=examples.dataset()
    hits,paths,families,_,_,numbers=data
    names={k for k,rows in hits.items() if any(h['board'] in projects for h in rows)}
    branches=set()
    for name in names:
        path=examples.canonical(paths[name])
        for i in range(1,len(path)+1):branches.add(tuple(path[:i]))
        if numbers[name]!=examples.lookup()[name]:raise ValueError('Unregistered example '+name)
    selected={'_'.join(path) for path in branches}
    if not names:raise ValueError('No verified examples')
    examples.publish(data,examples.PARTS,verify=verify,selected=selected,workers=1,only_examples=names)
    navigation(data,check=verify,selected=branches,workers=1)
    patterns.publish(staged_rules(),verify=verify,selected=set(projects),workers=1)
    circuits=published()
    for name in names:
        path=examples.PARTS/numbers[name]
        if not (path/'README.md').is_file() or not (path/'working.yaml').is_file():raise ValueError('Missing example '+name)
        ET.parse(path/'circuit.svg')
    from .checks import check_module_links
    links=0
    for s in projects:
        links+=check_module_links(examples.PARTS/projects[s]['project'])
        f=examples.PARTS/circuits[s]['pattern_example']
        if not (f/'README.md').is_file():raise ValueError('Missing pattern '+s)
        ET.parse(f.parents[1]/'pattern.svg')
    put(D/'pages.json',dict(boards=sorted(projects),local_module_links=links,function_examples=len(names),function_branches=len(selected),
                 patterns=len({tuple(circuits[s]['pattern']) for s in projects})))

if __name__=='__main__':
    import sys
    with queue_lock(D/'indexes'):
        publish('--verify' in sys.argv)

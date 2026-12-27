"""Attach source-backed harvest evidence without modifying the XML cache or its net names."""
from hashlib import md5
from mcp_server.storage.working import ROOT,checked,digest,read_json


def supplement(base,report):
    from boards.functional_blocks.catalogue.recovery.units.working import CASES as UNITS
    from boards.functional_blocks.catalogue.recovery.shield.working import CASES as SHIELDS
    identifier=base.parent.name
    key=md5(identifier.encode()).hexdigest()[:6]
    if key not in UNITS and key not in SHIELDS:
        return report
    data=read_json(checked(base,'analysis','functional_blocks.yaml'),{})
    evidence=data.get('evidence',{})
    if data.get('project_id')!=identifier or evidence.get('schematic_sha256')!=report['source_sha256']:
        return report
    unit=key in UNITS
    proof=evidence.get('recovered_placements' if unit else 'grounded_shields')
    if not proof:
        return report
    source=checked(ROOT,'config','part_details',identifier,'original','working.sch' if unit else 'working.kicad_sch')
    raw=checked(base,'mcp_assets','schematic','netlist.json')
    if (not source.is_file() or digest(source.read_bytes())!=proof['original']
            or digest(raw.read_bytes())!=evidence['files'].get(raw.relative_to(ROOT).as_posix())):
        return report
    warnings=list(report['warnings'])
    symbols={s['reference']:s for s in report['symbols']}
    if unit:
        warnings.append('Extra unit locations verified by physical pin sets against original Eagle gates.')
        for change in proof['changes']:
            p=change['placement']
            r=p['reference']
            s=symbols[r]
            if p not in s['placements']:
                symbols[r]=dict(s,placements=s['placements']+[p],pages=sorted(set(s['pages'])|{p['page']}))
    else:
        warnings.append(proof['note'])
        for change in proof['changes']:
            r=change['ref']
            symbols[r]=dict(symbols[r],source_ground_connection=change)
    return dict(report,warnings=warnings,symbols=list(symbols.values()))

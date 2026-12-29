"""Link verified components without substituting custom footprint or symbol geometry."""
import uuid
from kicad_agents import kicad_sexpr as sx


def field(part_id, identity, pcb):
    # No externally supplied expression fragments. Model and geometry stay untouched.
    if pcb:
        uid = uuid.uuid5(uuid.NAMESPACE_URL, 'oomp-id:'+identity)
        node = sx.parse(f'(property "OOMP_ID" "" (at 0 0) (layer "F.Fab") (hide yes) (uuid "{uid}") (effects (font (size 1 1) (thickness 0.15))))')
    else:
        node = sx.parse('(property "OOMP_ID" "" (at 0 0 0) (effects (font (size 1.27 1.27)) (hide yes)))')
    node[2] = sx.q(part_id)
    return node


def instances(items,pcb):
    """Separate duplicate legacy timestamps only on unnumbered NPTH mounts."""
    from collections import Counter
    values=[sx.value(item,"uuid",sx.value(item,"tstamp")) for item in items]
    counts=Counter(values)
    seen=set()
    for item,uid in zip(items,values,strict=True):
        key=uid
        if pcb and uid and counts[uid]>1:
            pads=sx.children(item,'pad')
            at=sx.child(item,'at')
            if not at or not pads or any(p[1] or p[2]!='np_thru_hole' or sx.children(p,'net') for p in pads):
                raise ValueError("Ambiguous electrical footprint identifier "+uid)
            key=uid+'@'+sx.dumps(at)
            if key in seen:raise ValueError("Coincident legacy mounting holes")
            seen.add(key)
        yield item,uid,key


def annotate(items, rows, pcb):
    for (item,uid,key), row in zip(instances(list(items),pcb),rows,strict=True):
        pid = row.get("oomp_id")
        if not pid or not uid:continue
        existing = [p for p in sx.children(item,"property") if p[1]=="OOMP_ID"]
        if existing:
            if len(existing)!=1 or existing[0][2]!=pid:
                raise ValueError("Conflicting OOMP_ID on "+uid)
            continue
        item.append(field(pid, key, pcb))
        row["linked_uuid"] = uid
        if key!=uid:row["linked_instance"]=key


def check_links(root, report):
    rows={}
    for entry in report['footprints']:
        if not entry.get('linked_uuid'):continue
        key=entry.get('linked_instance',entry['linked_uuid'])
        if key in rows:raise AssertionError('Duplicate linked identity '+key)
        rows[key]=entry
    for item,uid,key in instances(sx.children(root,"footprint"),True):
        row=rows.pop(key,None)
        if row:
            expected = field(row["oomp_id"], key, True)
            if row['linked_uuid']!=uid or sx.dumps(item[-1])!=sx.dumps(expected):
                raise AssertionError("Unexpected OOMP link "+uid)
            item.pop()
    if rows:raise AssertionError("Missing linked footprints")

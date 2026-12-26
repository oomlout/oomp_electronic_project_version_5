"""Deterministic, layout-first pilot. No designs from benchmark suites."""
from collections import defaultdict, Counter
import csv
from pathlib import Path
from random import Random
import re

HERE = Path(__file__).resolve().parent
KIT = HERE / "kit"
LIB = Path("E:/kicad_libraries/oomp_electronic_version_5/kicad_libraries")
MANIFEST = "e86777358cf186cf574bdf738de302d56215ce604ac0bf5366fa3b9a7db8ff27"
QUOTAS = dict(passives=150, optical=150, connectors=150, controls=100,
              discrete=150, power=100, logic=150, other=50)
SPLITS = ("train", "validation", "test")
SUPPORT = "electronic_resistor_0603_10000_ohm"
GROUPS = dict(passives="resistor capacitor", optical="led phototransistor photodiode",
              connectors="connector", controls="relay switch potentiometer",
              discrete="diode transistor", logic="sensor", other="crystal inductor ferrite fuse")


def category(row):
    if row["category"] == "ic":
        return "power" if "_ic_power_management_" in row["oomp_id"] else "logic"
    return next((k for k,v in GROUPS.items() if row["category"] in v.split()), None)


def candidates():
    rows = csv.DictReader((KIT/"oomp-sampling.csv").read_text("utf-8-sig").splitlines())
    return {r["oomp_id"]:dict(r, group=category(r)) for r in rows
            if category(r) and r["status"]=="complete" and r["number_sets"]=="match"
            and 2<=int(r["pin_numbers"])<=24 and r["machine_footprint"] and r["symbol"]}


def pools(parts, inherited=None):
    # Group identical footprint geometry even across component classes.
    # The common fixture resistor is never a primary or a new layout.
    by_group = defaultdict(set)
    for r in parts.values():
        by_group[r["group"]].add(r["machine_pad_layout"])
    owner = {parts[SUPPORT]["machine_pad_layout"]:"train"}
    rng = Random(491)
    if inherited is not None:
        # The joint release already assigned component families to splits. Give each
        # geometry one owner, then admit only IDs already in the matching split.
        counts = defaultdict(Counter)
        for name,r in parts.items():
            if name != SUPPORT and name in inherited:
                counts[r["group"],r["machine_pad_layout"]][inherited[name]]+=1
        for group,layouts in sorted(by_group.items(),key=lambda v:len(v[1])):
            for split in SPLITS[1:]:
                candidates=[k for k in sorted(layouts) if k not in owner and counts[group,k][split]]
                rng.shuffle(candidates)
                candidates.sort(key=lambda k:(counts[group,k]["train"],-counts[group,k][split]))
                target=max(1,round(len(layouts)/10))
                for k in candidates[:target]:
                    owner[k]=split
        for group,layouts in by_group.items():
            for k in sorted(layouts):
                if k not in owner and counts[group,k]:
                    owner[k]="train" if counts[group,k]["train"] else counts[group,k].most_common(1)[0][0]
    for group,layouts in sorted(by_group.items(),key=lambda v:len(v[1])):
        free = sorted(layouts-owner.keys())
        rng.shuffle(free)
        for split in SPLITS[1:]:
            for _ in range(max(0, max(1,round(len(layouts)/10))-sum(owner.get(x)==split for x in layouts))):
                if free:
                    owner[free.pop()] = split
        for layout in free:
            owner[layout] = "train"
    result = defaultdict(lambda:defaultdict(list))
    for name,r in parts.items():
        if inherited is not None and inherited.get(name)!=owner[r["machine_pad_layout"]]:
            continue
        if name != SUPPORT:
            result[owner[r["machine_pad_layout"]],r["group"]][r["layout_pair"]].append(name)
    for group in result.values():
        for ids in group.values():
            rng.shuffle(ids)
    return result


def plan(parts, inherited=None):
    groups = pools(parts,inherited)
    for index,split in enumerate(SPLITS):
        factor = 10 if index else 1
        rng = Random(319+index)
        goals = (["blank"]*30 + ["existing"]*10 + ["already_done"]*5 +
                 ["lost_applied"]*5 + ["lost_absent"]*5 + ["open_pin"]*20 +
                 ["wrong_value"]*15 + ["blocked"]*10) * (10//factor)
        rng.shuffle(goals)
        picks = []
        for group,num in QUOTAS.items():
            bank = groups[split,group]
            keys = sorted(bank)
            rng.shuffle(keys)
            if not keys:
                raise ValueError(f"No candidates for {split} {group}")
            for j in range(num//factor):
                layout = keys[j%len(keys)]
                options = bank[layout]
                picks.append((group, options[(j//len(keys))%len(options)]))
        rng.shuffle(picks)
        # Reserve transfers among simpler exercises, including both solder variants.
        eligible = [i for i,(_,name) in enumerate(picks) if goals[i] not in ("blocked","already_done")
                    and int(parts[name]["pin_numbers"])<=8]
        transfer = set(rng.sample(eligible, min(len(eligible),240//factor)))
        for i,((group,name),goal) in enumerate(zip(picks,goals)):
            r = parts[name]
            yield dict(id=f"{split}-{i:04d}",split=split,group=group,part=name,
                       layout=r["layout_pair"],pins=int(r["pin_numbers"]),goal=goal,
                       family=f"{split}-{r['machine_pad_layout']}",transfer=i in transfer,
                       variant="hand" if r["hand_footprint"] and rng.randrange(2) else "machine",
                       x=round(1.27*rng.randint(39,68),2), y=round(1.27*rng.randint(40,77),2),
                       contact=rng.randrange(int(r["pin_numbers"])), guided=i%5==0)


if __name__=="__main__":
    cases=list(plan(candidates()))
    for split in SPLITS:
        items=[c for c in cases if c["split"]==split]
        print(split, len(items),len({c["part"] for c in items}),len({c["layout"] for c in items}),
              sum(c["transfer"] for c in items),Counter(c["goal"] for c in items))

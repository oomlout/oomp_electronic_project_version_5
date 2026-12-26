"""Check the complete pin table and authored overrides of published boards."""
from collections import Counter, defaultdict
import csv
import re

import yaml

from boards.definitions.working import identifier


FIELDS = ("reference","pin","name","description","net","side","x","y")


def check_rows(record, rows):
    """Keep repeated pad numbers and coincident contacts as distinct rows."""
    def signature(row):
        return tuple(str(row[k]) for k in FIELDS)

    errors = []
    expected = Counter(map(signature,record["cad"]["pins"]))
    published = Counter(map(signature,rows))
    if expected != published:
        errors.append(f"CAD vs CSV: {sum((expected-published).values())} missing, "
                      f"{sum((published-expected).values())} extra")
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["reference"]].append(row)
    for ref, settings in record.get("connector_overrides",{}).items():
        if settings.get("include") is False:
            if grouped.get(ref):
                errors.append(f"{ref} explicitly excluded but present")
            continue
        if not grouped.get(ref):
            errors.append(f"Missing connector {ref}")
            continue
        for pin, note in settings.get("pins",{}).items():
            contacts = [r for r in grouped[ref] if r["pin"]==str(pin)]
            if not contacts:
                errors.append(f"Missing pin {ref}.{pin}")
            for field in ("name","description"):
                if note.get(field) and any(r[field] != str(note[field]) for r in contacts):
                    errors.append(f"{ref}.{pin} differs in {field}")
    return errors


def audit(root, completed):
    counts, issues = Counter(), {}
    for key in completed:
        try:
            if not re.fullmatch("oomp_project_github_[a-z0-9_]+",key):
                raise ValueError("Invalid board ID")
            source = root/"config/part_details"/key/"working.yaml"
            data = yaml.load(source.read_bytes(),Loader=getattr(yaml,"CSafeLoader",yaml.SafeLoader))
            if identifier(data)!=key or data["cad"]["status"]!="ready":
                raise ValueError("Expected matching identity and ready CAD")
            table = root/"parts"/key/"oomp_normalized/presentation/pinout.csv"
            with table.open(encoding="utf-8-sig",newline="") as f:
                reader = csv.DictReader(f)
                if not set(FIELDS).issubset(reader.fieldnames or []):
                    raise ValueError("Incomplete pinout CSV columns")
                rows = list(reader)
            problems = check_rows(data,rows)
            if problems:
                issues[key] = problems
                continue
            counts["verified"] += 1
            counts["contacts"] += len(rows)
            counts["with_overrides"] += int(bool(data.get("connector_overrides")))
        except (OSError, ValueError, TypeError, KeyError, yaml.YAMLError, csv.Error) as exc:
            issues[key] = [str(exc)]
    return dict(summary=dict(counts), issues=issues)

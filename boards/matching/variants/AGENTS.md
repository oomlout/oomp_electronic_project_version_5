# Reviewing a component variant

Start with the [review index](../../../report/variant_review/README.md) and [switch rules](../../../config/component_matching/switch/working.yaml). Work on one family and layout per assignment. Keep proposals in a separate folder under data_not_in_git/switch_review/proposals. Leave the component checkout, source CAD, generated decisions and published boards untouched during review.

## Evidence

1. Read the layout's working.yaml and decision.yaml. Check the original SHA-256 manifest, the converted board hash, and the saved analysis behind matches.json. Trace the named board reference from its symbol to every pad. The replay requires saved workbooks on this machine. An absent workbook requires matching that board again before replay.
2. Find the target's working.yaml and data/datasheet.pdf in the read-only electronics checkout. Check the drawing page and the full order table. Compare the machine-solder module when one exists. AYZ0202 uses the dimensioned drawing alone. A new document revision invalidates the drawing check until reviewed.
3. Compare the footprint in local coordinates. Check pad size, angle relative to the footprint, pitch, shape, numbering and drilled holes. The grey circle is the non-plated pad envelope. The black centre is the drill. Treat back-side mirroring separately. Keep the slim KMR2 and reduced EVQ-Q2 separate.
4. For a tactile switch, prove the two horizontal contact pairs are internally common and connect to distinct PCB nets. Check the schematic pin pairing and any named net disagreement. For AYZ0202 verify terminals 1–2–3 and 4–5–6 with 2 and 5 common, both 0.85 mm locating holes, and the actual use of each pole. Investigate three-pin symbols separately.
5. The grouping key uses numbered geometry and net equality. Compare every placement inside a group. A missing pin, unexplained alias or contradictory order code can change a single result. Look at the specific board's CAD before resolving a disagreement. A diagram illustrates one selected placement, with conflicts shown first.

## Probable geometry

Use the shared limits in the [switch configuration](../../../config/component_matching/switch/working.yaml) for both switches and [other packages](../../../config/component_matching/variants/working.yaml). Compare each rectangular or rounded rectangular signal pad after centring the footprint. Keep the maximum absolute change on each axis across all pads. The inclusive limits are 0.30 mm in X and Y and 40% each in width and height. Keep nominal and minimum-met decisions distinct. Do not apply these limits to drill diameters, pin counts, arbitrary aliases or unrelated packages.

- RKB2 uses the B-176 drawing. EG1390 has two rows of O, P, S contacts, P common, and two 0.9 ± 0.1 mm drills. Merge split units only for disjoint pin sets from the same symbol.
- For the 4UCON 20329, inspect the five signal pads, the two positioning holes and all six shell contacts. The support drills are observed variants. Verify mechanical fit and the board edge separately. The matcher cannot establish these from the signal row.
- Use the specified datasheet page for each diode, checking polarity and independent nets. For NSR0320 use the overall span less one pad width. For the ICs use the pinned KiCad module, the reviewed quarter-turn orientation, numbered pitch and supply pins. A mirrored footprint still needs review.
- The [package CSV](../../../report/variant_review/packages.csv) records the per-reference results and hashes. Existing MBR0540 and NSR0320 standard footprints keep their previous matching path. Inspect the switch evidence packets for individual pad and net tables.

## Decision and regression

Record family, board IDs and references, layout and wiring keys, source hashes, drawing page, actual and expected dimensions, net evidence, contradictions, proposed rule and counterexample. Separate contact consistency, drawing comparison, representative family and exact order. Never infer force, height, voltage rating, actuator or an actual purchase from a footprint. A family match alone cannot supply a JLC purchasing code. Manual board overrides keep precedence.

A lead can integrate a reusable rule in the [policy](../../../config/component_matching/switch/working.yaml) and [resolver](working.py) after testing positives and near misses. Add tests for mirrored, missing, conflicting and alternate footprints. Review every changed decision before accepting a policy update. Preserve non-pilot aliases. The normal local make.bat all command uses the rules during matching. Regenerate this pilot report separately from the project root.

```powershell
.\.venv\Scripts\python.exe -m boards.matching.variants.report
.\.venv\Scripts\python.exe -m boards.matching.variants.report --check
.\.venv\Scripts\python.exe -m pytest -q tests/test_switch_variant_review.py tests/test_component_intake.py tests/test_matching_index.py tests/test_imported_footprint_matching.py tests/test_match_resume.py
```

The report follows the original recommendations for the configured layouts. It does not assign new part IDs. Leave the review decision open when available evidence cannot separate variants. Do not treat a family match as approval for production or as a hardware test.

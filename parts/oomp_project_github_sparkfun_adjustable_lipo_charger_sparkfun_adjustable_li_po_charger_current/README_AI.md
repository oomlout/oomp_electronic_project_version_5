<!-- oomp:reference:start -->
# Sparkfun Adjustable Li Po Charger

[Definition](../../config/part_details/oomp_project_github_sparkfun_adjustable_lipo_charger_sparkfun_adjustable_li_po_charger_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_adjustable_lipo_charger_sparkfun_adjustable_li_po_charger_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `207b9e017db4d6bdb132f0991ea3b5ea29f73dfe5f5c55a5ae44900f1cae089b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_sparkfun` · proposed · machine · 70 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_adjustable_lipo_charger_sparkfun_adjustable_li_po_charger_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 15 | B5, B1, B4, B6, B7, B9, B8, B2 | 0.00 |
| `N$1` | control | 2 | B3, B1 | 10.39 |
| `PROG` | control | 8 | B2, B1 | 25.13 |
| `VCC` | supply | 6 | B1, B3, B9, B8, B4 | 63.95 |
| `V_BATT` | supply | 5 | B5, B1, B6, B7 | 51.41 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Spark Fun Li Po Charger Plus

[Definition](../../config/part_details/oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `48a3cafb39619ae81f3121db6dde59b49ddace2e4457a71f0e3ac46767e9fad1`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_sparkfun` · proposed · machine · 63 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 22 | B1, B9, B11, B10, B2, B3, B7, B8 | 0.00 |
| `PG` | control | 2 | B5, B1 | 7.65 |
| `PROG` | control | 3 | B2, B1 | 5.79 |
| `STAT1` | control | 2 | B6, B1 | 2.66 |
| `STAT2` | control | 2 | B4, B1 | 2.56 |
| `THERM` | control | 3 | B3, B1 | 15.85 |
| `VDD` | supply | 8 | B1, B5, B4, B6, B11 | 41.64 |
| `V_BATT` | supply | 5 | B1, B9, B10 | 20.42 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

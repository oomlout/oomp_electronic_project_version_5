<!-- oomp:reference:start -->
# Adafruit bq25185 Breakout1

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout1_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout1_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ba690c0b42774a47e5f28ea3f875f8d02c32fd5e5074d8d4424e32bae2b1ecf2`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_adafruit` · proposed · machine · 99 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout1_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `/CE` | control | 3 | B1, B13, B11 | 18.67 |
| `5.0V` | supply | 7 | B1, B6, B7, B14, B15, B8 | 58.43 |
| `GND` | return | 26 | B1, B14, B8, B9, B5, B11, B10, B4, B3, B12, B15, B16 | 14.87 |
| `ISET` | control | 5 | B1, B13, B3 | 20.72 |
| `STAT1` | control | 3 | B1, B13, B7 | 29.64 |
| `STAT2` | control | 3 | B1, B13, B6 | 36.70 |
| `THERM` | control | 3 | B1, B13, B5 | 19.52 |
| `USB` | supply | 3 | B2, B16 | 8.45 |
| `VBAT` | supply | 4 | B1, B14, B12 | 32.48 |
| `VBUS` | supply | 4 | B1, B2 | 22.81 |
| `VSET` | control | 4 | B1, B13, B4 | 28.94 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Adafruit bq25185 with 3.3 V Output

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `41d9560fc2757feca15d5b7beed0bb500ce5110a4aef0f256a6469a2c46e2411`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_buck_adafruit` · partial · machine · 97 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify IC1 TLV62569 versus AP3429/A and L1 252012CDMCDDS-2R2MC versus NRH2412T.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bq25185_with_3_3_v_buck_pcb_adafruit_bq25185_with_3_3_v_output_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | supply | 7 | B4, B15, B14, B5, B8 | 26.63 |
| `5.0V` | supply | 8 | B4, B1, B6, B7, B15, B17 | 35.88 |
| `EN` | control | 3 | B4, B14, B17 | 13.80 |
| `FB` | feedback | 3 | B4, B5 | 9.73 |
| `GND` | control, return | 25 | B4, B1, B15, B14, B8, B10, B11, B5, B9, B12, B3, B13, B16 | 36.78 |
| `ISET` | control | 3 | B1, B3 | 3.31 |
| `Net-(IC1-SW)` | switch_node | 2 | B4 | 2.22 |
| `Net-(IC2-VBUS)` | supply | 4 | B1, B2 | 10.55 |
| `STAT1` | control | 2 | B1, B7 | 11.06 |
| `STAT2` | control | 2 | B1, B6 | 17.03 |
| `THERM` | control | 2 | B1, B9 | 2.85 |
| `VBAT` | supply | 4 | B1, B14, B13 | 13.90 |
| `VBUS` | supply | 4 | B2, B14, B16 | 18.40 |
| `VIN` | supply | 2 | B2, B14 | 3.13 |
| `VSET` | control | 2 | B1, B12 | 2.52 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Adafruit Power Boost 500 C

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a2caae2d4318de5f6e36c133a91ee4e93d4fedd1cd4c3247b74b611beabae0fb`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_boost_adafruit` · partial · machine · 104 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify Q1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5.0V` | supply | 12 | B1, B14, B12, B8, B2, B5, B13 | 36.21 |
| `ENABLE` | control | 3 | B12, B16, B1 | 24.18 |
| `GND` | return | 38 | B10, B1, B6, B14, B12, B11, B4, B7, B3, B2, B8, B9, B5, B13, B15 | 56.44 |
| `LBO` | control | 3 | B12, B4, B1 | 42.02 |
| `Net-(L1-2)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-FB)` | feedback | 3 | B2, B1 | 5.39 |
| `Net-(U1-LBI)` | control | 3 | B3, B1 | 4.65 |
| `Net-(U2-PROG)` | control | 2 | B9, B6 | 1.75 |
| `Net-(U2-STAT)` | control | 3 | B7, B6 | 13.08 |
| `VBAT` | supply | 10 | B10, B1, B12, B4, B3, B16, B6 | 36.66 |
| `VDD1` | supply | 5 | B6, B11, B7, B15 | 19.49 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

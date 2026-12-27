<!-- oomp:reference:start -->
# Adafruit Power Boost 1000 C

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4d18cdb04735f5c403a99e2386e31be100b53abd7308b9fe7745559c1d1996c0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_boost_adafruit` · partial · machine · 130 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify T1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5.0V` | supply | 12 | B1, B18, B15, B2, B10, B5, B16 | 29.18 |
| `ENABLE` | control | 3 | B15, B19, B1 | 13.21 |
| `GND` | return | 42 | B14, B1, B6, B18, B17, B15, B4, B10, B3, B2, B7, B5, B11, B12, B13, B16 | 27.48 |
| `LBO` | control | 3 | B15, B4, B1 | 21.21 |
| `Net-(L1-2)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-FB)` | feedback | 3 | B2, B1 | 3.90 |
| `Net-(U1-LBI)` | control | 3 | B3, B1 | 4.13 |
| `Net-(U2-STAT1/LBO)` | control | 2 | B8, B6 | 5.01 |
| `Net-(U2-STAT2)` | control | 2 | B9, B6 | 7.78 |
| `Net-(U2-THERM)` | control | 2 | B13, B6 | 4.29 |
| `VBAT` | supply | 10 | B1, B15, B3, B19, B4, B6 | 30.89 |
| `VBUS` | control, supply | 12 | B6, B8, B17, B9, B15, B7 | 42.52 |
| `VLIPO` | reference_or_sense, supply | 6 | B14, B6, B15 | 21.45 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

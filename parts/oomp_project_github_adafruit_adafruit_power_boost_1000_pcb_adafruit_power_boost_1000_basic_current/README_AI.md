<!-- oomp:reference:start -->
# Adafruit Power Boost 1000 Basic

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4b8ab9cc56f581298a61f3c4a4f94f7679c3ccd7c88cb09225754bd75385488a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_boost_adafruit` · partial · machine · 78 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify T1 marked MMUN2133LT1G against Eagle technology MUN2114T1 and check R3 against sheet notes.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5.0V` | supply | 13 | B1, B11, B8, B2, B6, B5, B10 | 29.35 |
| `ENABLE` | control | 3 | B8, B12, B1 | 18.65 |
| `GND` | return | 28 | B7, B1, B11, B8, B4, B6, B3, B2, B5, B10, B9 | 8.02 |
| `LBO` | control | 3 | B8, B4, B1 | 27.81 |
| `Net-(L1-2)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-FB)` | feedback | 3 | B2, B1 | 9.32 |
| `Net-(U1-LBI)` | control | 3 | B3, B1 | 4.02 |
| `VBAT` | supply | 10 | B7, B1, B8, B3, B12, B4, B9 | 38.63 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

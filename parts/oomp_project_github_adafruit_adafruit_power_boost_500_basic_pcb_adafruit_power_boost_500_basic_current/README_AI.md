<!-- oomp:reference:start -->
# Adafruit Power Boost 500 Basic

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3ded3c481bb410faaca78f79a88bd1f1122b9d19b74fc407f3526803fdf5293d`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_boost_adafruit` · partial · machine · 74 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify Q1 MMUN2133LT1G against MUN2114T1 and R3 marked 1.87M against the 1.85M note.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5.0V` | supply | 12 | B1, B10, B8, B6, B2, B5, B9 | 36.21 |
| `ENABLE` | control | 3 | B8, B11, B1 | 25.08 |
| `GND` | return | 26 | B7, B1, B10, B8, B4, B3, B2, B6, B5, B9 | 31.75 |
| `LBO` | control | 3 | B8, B4, B1 | 26.97 |
| `Net-(L1-2)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-FB)` | feedback | 3 | B2, B1 | 5.39 |
| `Net-(U1-LBI)` | control | 3 | B3, B1 | 5.66 |
| `VBAT` | supply | 9 | B7, B1, B8, B4, B3, B11 | 29.64 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

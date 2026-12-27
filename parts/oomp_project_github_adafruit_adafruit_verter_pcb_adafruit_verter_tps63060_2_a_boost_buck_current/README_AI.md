<!-- oomp:reference:start -->
# Adafruit Verter TPS63060 2 A Boost Buck

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b8122c803cd13fd2a0a4f176cbdd3e9c85758417e6a68f25dbef29eb0ddeb6e9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_buck_boost_adafruit` · partial · machine · 79 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify L1 marked NRS5030T1R0NMGJ against TDK_VLC5045 before reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5.0V` | supply | 13 | B1, B9, B3, B6, B2, B4, B8 | 41.36 |
| `ENABLE` | control | 3 | B6, B10, B1 | 9.34 |
| `GND` | return | 30 | B1, B2, B9, B6, B3, B5, B4, B7, B8 | 27.65 |
| `Net-(U1-FB)` | feedback | 4 | B2, B1 | 10.37 |
| `Net-(U1-VAUX)` | supply | 2 | B1 | 2.04 |
| `PG` | control | 4 | B6, B3, B1 | 61.08 |
| `VIN` | supply | 6 | B1, B6, B10, B7 | 18.61 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Adafruit SIM808 Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e0cec28485d8885a7b1d63e6dc8f1aa31d3091e00a1423b7a8d4a7c3486c1772`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_communication_cellular_adafruit` · partial · machine · 228 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Verify IC1 74VHCT125PW versus ABT technology and Q1 DTC143ZUAT106 versus MUN2211T1 before reuse.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_fona_808_breakout_pcb_adafruit_sim808_breakout_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+5V` | supply | 5 | B1, B2, B18, B22 | 35.22 |
| `1.8V` | supply | 3 | B31, B12, B21 | 36.03 |
| `2.8V` | supply | 3 | B8, B33, B12 | 4.67 |
| `GND` | return | 59 | B1, B29, B30, B28, B9, B4, B5, B14, B32, B31, B2, B11, B18, B7, B6, B3, B10, B23, B12, B15, B22, B16, B21 | 3.82 |
| `Net-(U2-PROG)` | control | 2 | B10, B1 | 2.24 |
| `Net-(U2-STAT)` | control | 3 | B2, B1 | 9.93 |
| `VBAT` | supply | 12 | B29, B30, B28, B14, B32, B3, B17, B18, B1, B12 | 102.12 |
| `VBUS` | supply | 1 | B12 | 0.00 |
| `VCCIO` | supply | 2 | B11, B18 | 12.89 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

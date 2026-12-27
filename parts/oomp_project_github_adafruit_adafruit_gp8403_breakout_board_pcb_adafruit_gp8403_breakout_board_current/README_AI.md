<!-- oomp:reference:start -->
# Adafruit GP8403 Breakout Board

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f041a43f72f42b98fb4b747b42f8d3f736e2fbc2418b4b9539393fde3d87549a`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_analog_converter_dac_i2c_adafruit` · proposed · machine · 84 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `12V` | supply | 6 | B2, B3, B10, B1 | 32.27 |
| `5.0V` | supply | 2 | B1 | 2.17 |
| `GND` | return | 24 | B2, B1, B11, B12, B7, B8, B13, B14, B10, B4, B5, B6, B3 | 4.15 |
| `Net-(L1-2)` | switch_node | 3 | B2 | 4.35 |
| `Net-(U3-FB)` | feedback | 4 | B3, B2 | 8.30 |
| `VCC` | control, supply | 14 | B2, B7, B9, B8, B4, B5, B6 | 70.68 |
| `VOUT0` | supply | 5 | B12, B14, B7, B10, B1 | 24.82 |
| `VOUT1` | supply | 5 | B11, B13, B7, B10, B1 | 27.19 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

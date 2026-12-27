<!-- oomp:reference:start -->
# Adafruit Terminal Block BFF

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_terminal_block_bff_pcb_adafruit_terminal_block_bff_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_terminal_block_bff_pcb_adafruit_terminal_block_bff_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c9f1a716aadeb412d7af8b59b34a1faeb80a784e4166e47ca510a84b1389bdfd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_battery_charger_terminal_breakout_adafruit` · proposed · machine · 79 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_terminal_block_bff_pcb_adafruit_terminal_block_bff_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+5V` | supply | 7 | B1, B5, B10, B8, B7 | 37.33 |
| `3.3V` | supply | 4 | B3, B8, B7 | 28.33 |
| `GND` | return | 15 | B1, B3, B4, B8, B2, B7, B6 | 17.12 |
| `Net-(U3-PROG)` | control | 3 | B2, B1 | 2.85 |
| `Net-(U3-STAT)` | control | 3 | B5, B4, B1 | 26.43 |
| `Net-(U3-VDD)` | supply | 2 | B1 | 3.07 |
| `VBAT` | supply | 4 | B1, B10, B6 | 8.53 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

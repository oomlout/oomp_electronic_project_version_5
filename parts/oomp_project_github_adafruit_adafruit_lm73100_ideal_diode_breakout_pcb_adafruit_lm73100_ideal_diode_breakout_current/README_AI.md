<!-- oomp:reference:start -->
# Adafruit LM73100 Ideal Diode Breakout

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_lm73100_ideal_diode_breakout_pcb_adafruit_lm73100_ideal_diode_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_lm73100_ideal_diode_breakout_pcb_adafruit_lm73100_ideal_diode_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `5ca5cdd63226b76018d761de763b730238da42c10827b2ae55c6dd9c4b5eef42`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_switch_ideal_diode_adafruit` · proposed · machine · 45 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_lm73100_ideal_diode_breakout_pcb_adafruit_lm73100_ideal_diode_breakout_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `EN` | control | 4 | B5, B2, B1 | 10.62 |
| `GND` | return | 10 | B1, B5, B2, B4, B3, B8, B6, B7 | 7.11 |
| `PGOOD` | control | 2 | B5, B1 | 5.90 |
| `VIN` | supply | 5 | B1, B5, B2, B6 | 30.30 |
| `VOUT` | supply | 5 | B1, B5, B4, B7 | 18.63 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

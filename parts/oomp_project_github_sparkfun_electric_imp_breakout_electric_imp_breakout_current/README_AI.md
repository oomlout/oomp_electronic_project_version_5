<!-- oomp:reference:start -->
# electric imp breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_electric_imp_breakout_electric_imp_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_electric_imp_breakout_electric_imp_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4ff7d98484f21e83e9a4aa7acc4c1999c81295d0cd5ee006c5fc161225db89ad`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_electric_imp_sparkfun` · proposed · machine · 64 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_electric_imp_breakout_electric_imp_breakout_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | reference_or_sense, supply | 9 | B1, B11, B9, B3, B4, B7 | 43.22 |
| `GND` | feedback, return | 17 | B1, B11, B9, B8, B6, B5, B2, B3, B7, B10 | 5.56 |
| `Net-(L1-1)` | switch_node | 2 | B1 | 2.86 |
| `VBAT` | supply | 3 | B6, B5, B2 | 12.13 |
| `VIN` | control, supply | 5 | B1, B8, B2 | 19.39 |
| `VUSB` | supply | 2 | B2, B10 | 20.76 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

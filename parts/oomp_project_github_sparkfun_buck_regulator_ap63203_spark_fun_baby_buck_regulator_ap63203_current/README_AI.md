<!-- oomp:reference:start -->
# Spark Fun Baby Buck Regulator AP63203

[Definition](../../config/part_details/oomp_project_github_sparkfun_buck_regulator_ap63203_spark_fun_baby_buck_regulator_ap63203_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_buck_regulator_ap63203_spark_fun_baby_buck_regulator_ap63203_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0c3d6b4ada1a6990ebd2eee83d7a9e7e68bf6a28ff6e328dd8ed50dcf3596f22`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_buck_sparkfun` · proposed · machine · 24 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_buck_regulator_ap63203_spark_fun_baby_buck_regulator_ap63203_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | feedback, supply | 5 | B1, B3 | 1.47 |
| `EN` | control | 4 | B3, B2, B1 | 24.05 |
| `GND` | return | 6 | B1, B3, B2 | 0.00 |
| `Net-(L1-1)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-BST)` | switch_node | 2 | B1 | 2.38 |
| `VIN` | supply | 4 | B1, B3, B2 | 0.00 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

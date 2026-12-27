<!-- oomp:reference:start -->
# Spark Fun Buck Regulator AP63203

[Definition](../../config/part_details/oomp_project_github_sparkfun_buck_regulator_ap63203_spark_fun_buck_regulator_ap63203_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_buck_regulator_ap63203_spark_fun_buck_regulator_ap63203_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `53bcb2f7ba7c6f8aa5590e98a0b218382b328279b5960c05e451d1461de5e8fa`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_buck_sparkfun` · proposed · machine · 38 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_buck_regulator_ap63203_spark_fun_buck_regulator_ap63203_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | feedback, supply | 7 | B1, B6, B4, B3 | 2.51 |
| `EN` | control | 4 | B4, B2, B1 | 20.58 |
| `GND` | return | 11 | B1, B3, B6, B4, B5, B2 | 0.00 |
| `Net-(L1-1)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-BST)` | switch_node | 2 | B1 | 2.43 |
| `VIN` | supply | 6 | B1, B6, B4, B5, B2 | 17.51 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

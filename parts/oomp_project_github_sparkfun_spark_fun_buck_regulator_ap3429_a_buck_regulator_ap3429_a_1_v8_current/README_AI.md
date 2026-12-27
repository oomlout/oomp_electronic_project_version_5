<!-- oomp:reference:start -->
# Buck Regulator AP3429 A 1 V8

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_buck_regulator_ap3429_a_buck_regulator_ap3429_a_1_v8_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_buck_regulator_ap3429_a_buck_regulator_ap3429_a_1_v8_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `86ab9dc19d1cc2659e7c15ced0010c67416c30800c72315ec10f62d70105ecef`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_buck_sparkfun` · proposed · machine · 44 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_buck_regulator_ap3429_a_buck_regulator_ap3429_a_1_v8_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `EN` | control | 3 | B4, B7, B1 | 45.97 |
| `GND` | return | 13 | B1, B3, B6, B5, B4, B2 | 0.97 |
| `N$1` | switch_node | 2 | B1 | 2.08 |
| `N$2` | feedback | 4 | B2, B1 | 8.62 |
| `VIN` | supply | 6 | B1, B6, B5, B4, B7 | 0.00 |
| `VOUT` | supply | 10 | B2, B1, B6, B4, B3 | 17.85 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

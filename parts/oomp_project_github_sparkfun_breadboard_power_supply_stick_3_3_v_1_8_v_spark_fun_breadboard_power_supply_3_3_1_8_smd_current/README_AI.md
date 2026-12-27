<!-- oomp:reference:start -->
# Spark Fun Breadboard Power Supply 3.3 1.8 SMD

[Definition](../../config/part_details/oomp_project_github_sparkfun_breadboard_power_supply_stick_3_3_v_1_8_v_spark_fun_breadboard_power_supply_3_3_1_8_smd_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_breadboard_power_supply_stick_3_3_v_1_8_v_spark_fun_breadboard_power_supply_3_3_1_8_smd_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `a4d667cbec0de5786b3361c14fcf63cb85f24084c257fa1c27d79db9915c0786`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_power_converter_linear_sparkfun` · proposed · machine · 45 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_breadboard_power_supply_stick_3_3_v_1_8_v_spark_fun_breadboard_power_supply_3_3_1_8_smd_current/functional_blocks.html

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `GND` | return | 13 | B1, B14, B5, B8, B13, B9, B12, B3, B2 | 14.28 |
| `RAW` | supply | 3 | B1, B16 | 24.40 |
| `VCC` | supply | 9 | B1, B6, B7, B10, B11, B2, B3 | 80.09 |
| `VIN` | supply | 4 | B14, B13, B15 | 35.98 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

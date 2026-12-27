<!-- oomp:reference:start -->
# Spark Fun Mini Moto

[Definition](../../config/part_details/oomp_project_github_sparkfun_mini_moto_spark_fun_mini_moto_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_mini_moto_spark_fun_mini_moto_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `497cc49b75234ef699eee9b5f39edbb4299600b9dd5d05e17ddd007ff5eb13a8`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_sparkfun` · proposed · machine · 49 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mini_moto_spark_fun_mini_moto_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B4) | Bridge supply | GND and VCC are shared by J1–4, U1 and C1. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B5) | Bridge supply | GND and VCC are shared by J1–4, U1 and C1. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B6) | Bridge outputs | OUT1 and OUT2 connect to U1 and J6 in the same order. |
| [J7](oomp_normalized/presentation/functional_blocks.html#B7) | Motor bus and fault | Pairs 1/2, 3/4, 5/6 and 7/8 expose FAULT, SDA, SCL and GND. FAULT pulls to VCC via R4. |
<!-- catalogue-blocks:end -->

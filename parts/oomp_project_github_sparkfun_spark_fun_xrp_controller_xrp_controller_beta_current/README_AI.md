<!-- oomp:reference:start -->
# XRP Controller Beta

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c137ed31e4fdf7e6f14fd6f2e1a7dfc2e0cc6fc99ae2ce460a819d99d03aecdd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_controller_robot_sparkfun` · proposed · machine · 328 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J7](oomp_normalized/presentation/functional_blocks.html#B46) | Servo outputs | 5V to C11. GND to MOT_PWR0. RP_IO16/S1_OUT to U1. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B47) | Servo outputs | 5V to C11. GND to MOT_PWR0. RP_IO17/S2_OUT to U1. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B48) | Pico W host | IO18 and IO19 carry SDA and SCL. Encoder pairs and motor controls share the host with IO16 and IO17 servo outputs. |
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Spark Fun 6 Do F ISM330 DHCX Qwiic Micro

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_ism330_dhcx_spark_fun_6_do_f_ism330_dhcx_qwiic_micro_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_ism330_dhcx_spark_fun_6_do_f_ism330_dhcx_qwiic_micro_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `e904b2a6321c35ec2a5561db2d90ec6ccb1547d62974078ea40452ffb841ef3b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_sparkfun` · proposed · machine · 50 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_ism330_dhcx_spark_fun_6_do_f_ism330_dhcx_qwiic_micro_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B9) | Motion alert | INT1 reaches U1. INT2 has no assigned contact. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B10) | GND taps | All assigned contacts share GND. |
<!-- catalogue-blocks:end -->

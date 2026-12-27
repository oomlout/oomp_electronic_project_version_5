<!-- oomp:reference:start -->
# Spark Fun Qwiic Bus Endpoint

[Definition](../../config/part_details/oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7f6e4bb996d990694e048a3f1314b19d9d9223cce238914fa18d6f9d86b3cd13`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_interface_differential_i2c_sparkfun` · proposed · machine · 78 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J8](oomp_normalized/presentation/functional_blocks.html#B4) | Local bus | SCL and SDA reach U1 and the Qwiic ports. I2C0 selects pull-ups. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B7) | Buffer enable | EN goes directly to U1. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B8) | Cable access | GRN_P and GRN_N reach J3 pins 3 and 6. The row also carries VCC_1 and GND. |
| [J6](oomp_normalized/presentation/functional_blocks.html#B9) | Cable access | GRN_P and GRN_N reach J3 pins 3 and 6. The row also carries VCC_1 and GND. |
<!-- catalogue-blocks:end -->

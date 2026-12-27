<!-- oomp:reference:start -->
# SparkFun OpenScale - IoT

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `1e59d76f41a42af8812bd722344fe6f3d8bc561342dc107594e5e450244802ed`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_load_cell_sparkfun` · proposed · machine · 304 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B41) | Power enable | PWR_EN to U4. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B42) | B channel | /B+ to U3. /B- to U3. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B43) | Bridge corner | GND to U2. Net-(J1-Pin_1) to J3. Net-(J1-Pin_2) to J2. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B44) | Bridge corner | A- to J12. Net-(J1-Pin_2) to J1. Net-(J2-Pin_1) to J4. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B45) | Bridge corner | A+ to J12. Net-(J1-Pin_1) to J1. Net-(J3-Pin_2) to J4. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B46) | Bridge corner | Net-(J2-Pin_1) to J2. Net-(J3-Pin_2) to J3. VDDA to C3. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B47) | Temperature | TEMP_DATA also reaches J7. Verify the sensor protocol and 3.3V supply. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B48) | A channel | A+ to J15. A- to J15. GND to U2. VDDA to C3. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B49) | Serial interface | 5V to U3. GND to U2. Interface_RX1 to Q6. Interface_TX1 to Q5. |
<!-- catalogue-blocks:end -->

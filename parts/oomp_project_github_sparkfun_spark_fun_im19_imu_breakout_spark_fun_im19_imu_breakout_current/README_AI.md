<!-- oomp:reference:start -->
# SparkFun 9DoF IMU Breakout - IM19

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c2a9f7c9c9aee125b1d160238b2548936365d2325a7a4c3ba78ee8d783b39b49`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_inertial_sparkfun` · proposed · machine · 185 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B22) | Triple UART | RXD1 to RXD3 and TXD1 to TXD3 reach U2. Check CH342_EN before using the first two pairs. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B23) | Control and PPS | Boot, PPS, GPIO and reset reach U2. CH342_EN controls U4. Confirm 3V3_EN before applying VIN. |
<!-- catalogue-blocks:end -->

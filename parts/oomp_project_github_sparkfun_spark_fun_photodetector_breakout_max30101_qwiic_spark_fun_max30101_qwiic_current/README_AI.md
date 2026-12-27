<!-- oomp:reference:start -->
# Spark Fun MAX30101 Qwiic

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `163a1e2eb8b301e64eff95bfe68847083655cc35b20e70cdf0723850075e1b51`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_sparkfun` · proposed · machine · 90 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B3) | Optical bus | SCL and SDA reach Q6 and Q8 on the 3.3V side. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B9) | Logic supply | 1.8V reaches U2 VDD and both MOSFET gates. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B10) | Sensor alert | INT reaches U2 and R5 toward JP2. |
<!-- catalogue-blocks:end -->

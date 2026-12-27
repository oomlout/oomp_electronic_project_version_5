<!-- oomp:reference:start -->
# Spark Fun d To F TMF8821

[Definition](../../config/part_details/oomp_project_github_sparkfun_spark_fun_qwiic_d_to_f_imager_tmf882_x_spark_fun_d_to_f_tmf8821_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_spark_fun_qwiic_d_to_f_imager_tmf882_x_spark_fun_d_to_f_tmf8821_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b75feecaf7693b429512831a9e3a24695d988cfffd3b38e5fc22ca462deb5673`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_sparkfun` · proposed · machine · 51 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_qwiic_d_to_f_imager_tmf882_x_spark_fun_d_to_f_tmf8821_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J6](oomp_normalized/presentation/functional_blocks.html#B2) | Range sensor | SCL and SDA reach the sensor and both Qwiic sockets. I2C0 selects the 2.2k pull-ups. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B7) | Range control | INT and EN have 10k pull-ups. GPIO0/SYNC and GPIO1 also reach U$1. |
<!-- catalogue-blocks:end -->

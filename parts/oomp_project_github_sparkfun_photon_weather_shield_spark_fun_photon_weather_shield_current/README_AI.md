<!-- oomp:reference:start -->
# Spark Fun Photon Weather Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `536646978b124320e110ce0b717970de02530e163d7fbde890ff6a051e8814a6`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_shield_i2c_sparkfun` · proposed · machine · 153 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_photon_weather_shield_spark_fun_photon_weather_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | I²C access | SCL/SDA share both sensors. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B20) | Serial access | RXI and TXO reach the Photon. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B21) | Moisture input | SOIL_MOIST and SOIL_MOIST_POWER share a ground contact. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | Control contacts | SOIL_TEMP has a 3.3V pull-up via R1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B23) | Photon weather sensors | SCL, SDA, RXI and TXO accompany rain, wind and soil sensor signals. |
<!-- catalogue-blocks:end -->

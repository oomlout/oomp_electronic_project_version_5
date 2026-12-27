<!-- oomp:reference:start -->
# ESP32 GPS Motion Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `67ad8d212fe4834bc372451794ae98d586527a746d362919c182b1b2f977089c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_shield_i2c_sparkfun` · proposed · machine · 164 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B15) | Serial access | GPS_RX/TX reach B1. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B16) | Host controls | GPS_LED, SD_CD and SD_CS reach B1. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B17) | Host buses | GPS serial, SCL/SDA and SD_DI/DO/SCK share the row. |
| [B1](oomp_normalized/presentation/functional_blocks.html#B18) | ESP32 sensor, GPS and card I/O | SCL and SDA share the rows with GPS_RX, GPS_TX, SD_CS, SD_CD, SD_SCK, SD_DI and SD_DO. |
<!-- catalogue-blocks:end -->

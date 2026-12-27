<!-- oomp:reference:start -->
# sparkfun esp32 environment sensor shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6fc767e2c60a61771a59ce18d78a39326f20ea8a57ededfdef17cd41fd0cc0f0`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_shield_i2c_sparkfun` · proposed · machine · 258 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B21) | External sensor | EXT_TEMPERATURE or SOIL_MOISTURE reaches B1 with 3.3V and ground. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B22) | External sensor | EXT_TEMPERATURE or SOIL_MOISTURE reaches B1 with 3.3V and ground. |
| [J10](oomp_normalized/presentation/functional_blocks.html#B23) | Host breakout | Matching pad numbers pair J9 with J10 and J11 with J12. |
| [J11](oomp_normalized/presentation/functional_blocks.html#B24) | Host breakout | Matching pad numbers pair J9 with J10 and J11 with J12. |
| [J12](oomp_normalized/presentation/functional_blocks.html#B25) | Host breakout | Matching pad numbers pair J9 with J10 and J11 with J12. |
| [J13](oomp_normalized/presentation/functional_blocks.html#B26) | I²C and control | CCS811 controls and LUX_INT accompany SCL/SDA. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B27) | Weather inputs | Wind, rain, soil and temperature signals reach separate B1 pins. |
| [J9](oomp_normalized/presentation/functional_blocks.html#B28) | Host breakout | Matching pad numbers pair J9 with J10 and J11 with J12. |
| [J8](oomp_normalized/presentation/functional_blocks.html#B29) | I²C access | SCL/SDA reach the three local sensors. |
| [B1](oomp_normalized/presentation/functional_blocks.html#B30) | ESP32 environment sensors | SCL and SDA accompany soil moisture, wind, rainfall, temperature and sensor controls. |
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Adafruit STCC4 and SHT41 CO2 Temperature and Humidity Sensor

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_pcb_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_pcb_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `cf6449fc052233b70586ebad748db9e8f7db53b9ae8fb520cbd342bf56e8b296`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_adafruit` · proposed · machine · 67 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_pcb_adafruit_stcc4_and_sht41_co2_temperature_and_humidity_sensor_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/blocks.html#B1) | CO₂ sensor I²C | SCL and SDA reach X1 via Q2. ADDR reaches X1, SJ2 and R2. The separate SHT41 bus stays local. |
<!-- catalogue-blocks:end -->

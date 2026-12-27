<!-- oomp:reference:start -->
# Adafruit Si7021 Temperature and Humidity

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_temperature_and_humidity_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_temperature_and_humidity_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `f2cbc01bcbb6dbd29793bc9bf1b09abcbc9dbd4a33c27929e9cba4554007af7b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_adafruit` · proposed · machine · 51 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_temperature_and_humidity_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B1) | Humidity sensor bus | SCL and SDA share the QT contacts and reach the 3.3V sensor via Q3. VCC and 3.3V remain separate. |
<!-- catalogue-blocks:end -->

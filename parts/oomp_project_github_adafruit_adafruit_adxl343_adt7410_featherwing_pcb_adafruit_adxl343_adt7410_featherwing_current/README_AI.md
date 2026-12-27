<!-- oomp:reference:start -->
# Adafruit ADXL343 ADT7410 Featherwing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_adxl343_adt7410_featherwing_pcb_adafruit_adxl343_adt7410_featherwing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_adxl343_adt7410_featherwing_pcb_adafruit_adxl343_adt7410_featherwing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b40c3db3a4a54848e8b95c262faa7f796f332ad7d5e9797784e306c17a190176`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_adafruit` · proposed · machine · 112 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_adxl343_adt7410_featherwing_pcb_adafruit_adxl343_adt7410_featherwing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Feather bus | SCL, SDA and GPIO contacts share MS1 alongside EN and USB. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Feather I/O | SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Thermal alerts | CT and INT from U1 have pull-ups R3 and R4. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B14) | Motion alerts | INT1 and INT2 from U2 have pull-ups R7 and R9. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B15) | Feather host | I²C reaches both sensors. SPI and serial signals pass through JP3. |
<!-- catalogue-blocks:end -->

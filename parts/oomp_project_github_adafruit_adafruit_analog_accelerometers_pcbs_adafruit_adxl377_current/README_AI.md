<!-- oomp:reference:start -->
# Adafruit ADXL377

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl377_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl377_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d4c5b67cfb8a343305e3b00b0021695b7940632da7b385da02fc2aec106490fa`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_adafruit` · proposed · machine · 38 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl377_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Acceleration and self-test | Pins 1–7 carry VIN, 3.3V, GND, SELFTEST, ZOUT, YOUT and XOUT. Each axis has its own 10 nF shunt capacitor. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.2 | 3.3V | U1.14 (VCC), U1.15 (VCC), U2.5 (OUT) | C4 10µF to GND | 36.23 |
| JP2.4 | SELFTEST | U1.2 (SELFTEST) | — | 9.08 |
| JP2.7 | XOUT | U1.5 (XOUT) | C3 0.01uF to GND | 12.99 |
| JP2.6 | YOUT | U1.4 (YOUT) | C2 0.01uF to GND | 12.86 |
| JP2.5 | ZOUT | U1.16 (ZOUT) | C1 0.01uF to GND | 14.74 |
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Adafruit ADXL335

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl335_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl335_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `73c4f498ffc05ff978cb9fd8122762d883f7cf0d52c4f83674f45de3aac4c52b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_adafruit` · proposed · machine · 32 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm markings and fitted part identity independently of the matching CAD.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl335_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B1) | Acceleration and self-test | Pins 1–7 carry +5V, +3V3, GND, ZOUT, YOUT, XOUT and ST. C4/C3/C2 shunt X/Y/Z. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP2.2 | +3V3 | IC1.14 (VS1), IC1.15 (VS), IC2.5 (VOUT) | C1 10uF to GND | 30.92 |
| JP2.7 | ST | IC1.2 (ST) | — | 17.27 |
| JP2.6 | XOUT | IC1.12 (XOUT) | C4 0.1uF to GND | 11.15 |
| JP2.5 | YOUT | IC1.10 (YOUT) | C3 0.1uF to GND | 8.68 |
| JP2.4 | ZOUT | IC1.8 (ZOUT) | C2 0.1uF to GND | 8.96 |
<!-- catalogue-blocks:end -->

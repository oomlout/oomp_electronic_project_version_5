<!-- oomp:reference:start -->
# Zio Ultrasonic Distance Sensor

[Definition](../../config/part_details/oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `210042ac5de756152c53b9ae480b3e4ab21c66f4261acced754feecfc3da3473`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_i2c_sparkfun` · proposed · machine · 155 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_zio_qwiic_ultrasonic_distance_sensor_zio_ultrasonic_distance_sensor_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B12) | Ultrasonic trigger and echo | TRIG reaches STM8 PB3 with R21 to ground. ECHO reaches PB2. Pins 1 and 4 carry +3V3 and GND. |
| [J5](oomp_normalized/presentation/functional_blocks.html#B13) | STM8 programming and reset | SWIM reaches U2 PA0 and NRST shares R19 and C4. Pins 1 and 4 carry GND and +3V3. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J1.3 | ECHO | U2.12 (PB2) | — | 18.46 |
| J1.2 | TRIG | U2.13 (PB3) | R21 10K ±1% to GND | 24.39 |
| J5.2 | NRST | U2.4 (NRST) | C4 100nF ±10% 50V to GND, R19 10K ±1% to +3V3 | 6.14 |
| J5.3 | SWIM | U2.3 (PA0) | — | 5.37 |
<!-- catalogue-blocks:end -->

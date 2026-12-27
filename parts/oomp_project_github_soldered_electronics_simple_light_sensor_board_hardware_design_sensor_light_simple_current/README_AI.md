<!-- oomp:reference:start -->
# Simple Light Sensor

[Definition](../../config/part_details/oomp_project_github_soldered_electronics_simple_light_sensor_board_hardware_design_sensor_light_simple_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_soldered_electronics_simple_light_sensor_board_hardware_design_sensor_light_simple_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `aba41680ac4d328c5c79d10321bbf53a89f428bd8ffaa62660080caeaecb54dc`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_analog_soldered_electronics` · proposed · machine · 31 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_simple_light_sensor_board_hardware_design_sensor_light_simple_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K1](oomp_normalized/presentation/functional_blocks.html#B4) | External sensor input | A0 and GND parallel K3. R1 pulls A0 toward 5V and C1 shunts it to GND at U1 pin 3. |
| [K2](oomp_normalized/presentation/functional_blocks.html#B5) | Analog and threshold outputs | A0 shares K1 and K3 with U1 pin 3. D0 taps U1 pin 1, R2 and the LED branch. Pins 1 and 4 carry GND and 5V. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K1.2 | A0 | K2.2, K3.1, U1.3 (1_IN+) | C1 0.1uF to GND, R1 10k to 5V | 29.84 |
| K2.2 | A0 | K1.2, K3.1, U1.3 (1_IN+) | C1 0.1uF to GND, R1 10k to 5V | 29.84 |
| K2.3 | D0 | U1.1 (1_OUT) | R2 10k to 5V, R3 2k2 to Net-(D1-A) | 22.41 |
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Obstacle Sensor TCRT5000

[Definition](../../config/part_details/oomp_project_github_soldered_electronics_obstacle_sensor_tcrt5000_breakout_hardware_design_sensor_obstacle_tcrt5000_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_soldered_electronics_obstacle_sensor_tcrt5000_breakout_hardware_design_sensor_obstacle_tcrt5000_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `64338879cfe73760125a68def83ff9666bee05fb66bb04e686d37ebf3e454afa`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_analog_soldered_electronics` · proposed · machine · 33 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_soldered_electronics_obstacle_sensor_tcrt5000_breakout_hardware_design_sensor_obstacle_tcrt5000_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [K1](oomp_normalized/presentation/functional_blocks.html#B4) | Reflectance and threshold | A0 taps the TCRT5000L collector and R3. D0 reaches U2 pin 1 with R4 pull-up and the LED branch. Pins 1 and 4 carry GND and 5V. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| K1.2 | A0 | U1.Coll, U2.3 (1_IN+) | C1 100n to GND, R3 10k to 5V | 35.30 |
| K1.3 | D0 | U2.1 (1_OUT) | R4 10k to 5V, R5 2k2 to Net-(D1-A) | 21.73 |
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# ACS723 Low Current Sensor

[Definition](../../config/part_details/oomp_project_github_sparkfun_current_sensor_breakout_acs723_low_current_acs723_low_current_sensor_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_current_sensor_breakout_acs723_low_current_acs723_low_current_sensor_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7ce002c37566412c30a84c8ad34bd7907055639598aaeda2d93d6482e361fc3b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 44 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_current_sensor_breakout_acs723_low_current_acs723_low_current_sensor_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B6) | Current path | Pin 1 joins J2 and U1 IP− pins 3/4. Pin 2 joins J1 and U1 IP+ pins 1/2. Separate from VO. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Amplified current output | Pin 2 is VO at U2 OUT after gain and offset adjustment. Pins 1 and 3 are VCC and GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J3.2 | IP+ | J1.P$1 (1), U1.1 (IP+), U1.2 (IP+) | — | 14.13 |
| J3.1 | IP- | J2.P$1 (1), U1.3 (IP-), U1.4 (IP-) | — | 13.41 |
| JP3.2 | VO | U2.1 (OUT) | C1 100pF to Net-(U2A--IN), R1 22k to Net-(U2A--IN) | 11.54 |
<!-- catalogue-blocks:end -->

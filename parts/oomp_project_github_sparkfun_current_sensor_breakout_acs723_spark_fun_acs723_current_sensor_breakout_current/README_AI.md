<!-- oomp:reference:start -->
# Spark Fun ACS723 Current Sensor Breakout

[Definition](../../config/part_details/oomp_project_github_sparkfun_current_sensor_breakout_acs723_spark_fun_acs723_current_sensor_breakout_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_current_sensor_breakout_acs723_spark_fun_acs723_current_sensor_breakout_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `d3adb7044fb514f8061186ef7f5d0974418bbc6419b3e0cda1535c4464774463`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 23 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_current_sensor_breakout_acs723_spark_fun_acs723_current_sensor_breakout_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B5) | Current sensor output | Pin 2 carries U1 VIOUT with C2 to ground. Pins 1 and 3 are VCC and GND. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B6) | Current path | Pin 1 joins J4 and U1 IP− pins 3/4. Pin 2 joins J2 and U1 IP+ pins 1/2. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J1.2 | Net-(U1-VIOUT) | U1.7 (VIOUT) | C2 1nF to GND | 15.17 |
| J3.2 | IP+ | J2.P$1 (1), U1.1 (IP+), U1.2 (IP+) | — | 13.63 |
| J3.1 | IP- | J4.P$1 (1), U1.3 (IP-), U1.4 (IP-) | — | 13.63 |
<!-- catalogue-blocks:end -->

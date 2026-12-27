<!-- oomp:reference:start -->
# Spark Fun ACS712 Low Current Sensor Board

[Definition](../../config/part_details/oomp_project_github_sparkfun_low_current_sensor_breakout_acs712_spark_fun_acs712_low_current_sensor_board_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_low_current_sensor_breakout_acs712_spark_fun_acs712_low_current_sensor_board_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `64dd05f81239f43b9cefc776094875eb7f810c8cfe7f52c8f512ba23de1c9350`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_sensor_breakout_sparkfun` · proposed · machine · 40 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_low_current_sensor_breakout_acs712_spark_fun_acs712_low_current_sensor_board_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B3) | Current path IP+ | Single contact on U1 IP+ pins 1/2, shared by JP1 and JP4. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B4) | Current path IP− | Single contact on U1 IP− pins 3/4, shared by JP2 and JP5. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Current path IP+ | Single contact on U1 IP+ pins 1/2, shared by JP1 and JP4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B6) | Current path IP− | Single contact on U1 IP− pins 3/4, shared by JP2 and JP5. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B7) | Amplified current output | Pin 2 is VO at U2 OUT after gain and offset adjustment. Pins 1 and 3 are 5V and GND. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP4.1 | IP+ | JP1.1, U1.1 (IP+), U1.2 (IP+) | — | 10.18 |
| JP5.1 | IP- | JP2.1, U1.3 (IP-), U1.4 (IP-) | — | 10.18 |
| JP1.1 | IP+ | JP4.1, U1.1 (IP+), U1.2 (IP+) | — | 10.18 |
| JP2.1 | IP- | JP5.1, U1.3 (IP-), U1.4 (IP-) | — | 10.18 |
| JP3.2 | VO | U2.1 (OUT) | C1 100pF to Net-(R3-CW), R1 47K to Net-(R3-CW) | 7.24 |
<!-- catalogue-blocks:end -->

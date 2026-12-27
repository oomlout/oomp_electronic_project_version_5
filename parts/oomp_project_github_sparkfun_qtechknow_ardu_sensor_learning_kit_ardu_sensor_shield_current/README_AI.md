<!-- oomp:reference:start -->
# Ardu Sensor Shield

[Definition](../../config/part_details/oomp_project_github_sparkfun_qtechknow_ardu_sensor_learning_kit_ardu_sensor_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_sparkfun_qtechknow_ardu_sensor_learning_kit_ardu_sensor_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `2ee064add2e5697a9bdc65a573469d1f373ee2b8ed55e75f5a3ffd1a4c9fe1ae`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_input_shield_sparkfun` · proposed · machine · 98 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qtechknow_ardu_sensor_learning_kit_ardu_sensor_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | A2 tap | A2 reaches JP11 pin 3 directly. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | A5 tap | A5 reaches JP11 pin 6 directly. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | A3 tap | A3 reaches JP11 pin 4 directly. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B9) | A4 tap | A4 reaches JP11 pin 5 directly. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B10) | Series outputs | Pins 1, 3 and 4 reach D3, D6 and D5 via R1, R3 and R2. Pin 2 returns ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B11) | Sensor rails | Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B12) | Sensor rails | Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B13) | Sensor rails | Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B14) | Sensor rails | Pin 4 takes 5V. Pins 2 and 3 return ground. Pin 1 is unassigned. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B15) | Analog row | A0 and A1 drive D1. A2 to A5 break out to JP1 through JP4. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B16) | Host supply | 5V and ground feed the auxiliary headers. RESET reaches S1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B17) | Lower outputs | D2, D4 and D7 drive D1. D3, D5 and D6 feed JP15 through resistors. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B18) | Upper outputs | D9 drives the buzzer. D8 and D10 to D13 drive the bargraph. |
<!-- catalogue-blocks:end -->

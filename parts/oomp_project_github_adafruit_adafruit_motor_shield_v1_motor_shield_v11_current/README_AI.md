<!-- oomp:reference:start -->
# Motor Shield v1.1

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v11_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v11_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `12477387b0ec585bc9e8de6f7cd3e7239504d78ad0d734133631a656634999dd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_motor_shield_parallel_adafruit` · partial · machine · 171 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v11_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Host breakout | Single host contact shared with J1. |
| [SER1](oomp_normalized/presentation/functional_blocks.html#B20) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [SERVO_2](oomp_normalized/presentation/functional_blocks.html#B21) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B22) | Power and control | Host rails include 9V, ground and VCC. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | Power and control | Host rails include 9V, ground and VCC. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B25) | Ground access | Shared contacts on GND. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B26) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B27) | Power rails | Shared contacts on VCC. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B28) | Motor control | Host rows distribute direction register signals and PWM enables. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B29) | Motor control | Host rows distribute direction register signals and PWM enables. |
<!-- catalogue-blocks:end -->

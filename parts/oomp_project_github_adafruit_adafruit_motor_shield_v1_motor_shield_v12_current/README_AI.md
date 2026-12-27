<!-- oomp:reference:start -->
# Motor Shield v1.2

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v12_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v12_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `c9e26bb9fb87aa2d6c8eebcbe550e55cf48e19220691cde7acd6a59eaca6591c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_motor_shield_parallel_adafruit` · partial · machine · 174 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_motor_shield_v1_motor_shield_v12_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B9) | Arduino motor controls | DIR_CLK, DIR_EN, DIR_LATCH and DIR_SER accompany six PWM lines. Verify D7 and D8. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B10) | Ground access | Shared contacts on GND. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B11) | Power rails | Shared contacts on VCC. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | Host breakout | Six host breakout lines. No analog function established by the labels. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Power rails | Shared contacts on GND, VCC. |
| [SER1](oomp_normalized/presentation/functional_blocks.html#B14) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [SERVO2](oomp_normalized/presentation/functional_blocks.html#B15) | Servo signal | PWM1A or PWM1B runs beside VCC and ground. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Power and control | Host supply row includes 9V, VCC and reset. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Motor control | Host rows distribute direction register signals and PWM enables. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | Motor control | Host rows distribute direction register signals and PWM enables. |
<!-- catalogue-blocks:end -->

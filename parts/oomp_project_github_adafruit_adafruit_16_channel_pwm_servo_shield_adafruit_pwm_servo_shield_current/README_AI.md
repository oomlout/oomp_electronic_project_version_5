<!-- oomp:reference:start -->
# Adafruit PWM Servo Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9ac979c2565a2bd8ae4bbb1542bd3d5ac3cb04d3c6f7c098513d9300d4cddc8e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_servo_shield_i2c_adafruit` · proposed · machine · 242 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$44](oomp_normalized/presentation/functional_blocks.html#B19) | Arduino servo interface | SCL and SDA control the PWM path alongside ground and signal breakout contacts. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B20) | I²C access | SCL and SDA reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | PWM outputs | PWM4–7 reach this row through individual series elements alongside 5.0V and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B22) | PWM outputs | PWM0–3 reach this row through individual series elements alongside 5.0V and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B23) | PWM outputs | PWM12–15 reach this row through individual series elements alongside 5.0V and ground. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B24) | PWM outputs | PWM8–11 reach this row through individual series elements alongside 5.0V and ground. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B25) | I²C and host row | SCL/SDA reach U1 alongside host breakout pins. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B26) | Power and control | Host power row includes reset and the SJ1 selection contacts. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B27) | Digital I/O | Eight digital contacts connect to the Arduino host. |
<!-- catalogue-blocks:end -->

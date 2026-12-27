<!-- oomp:reference:start -->
# PWMServo Featherwing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_pwm_servo_feather_wing_pcb_pwmservo_featherwing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_pwm_servo_feather_wing_pcb_pwmservo_featherwing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `ab36d3b2672dd17c35275de925108af51c7d7597d161fd5b8de088aa9be1e8c7`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_servo_shield_i2c_adafruit` · proposed · machine · 173 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pwm_servo_feather_wing_pcb_pwmservo_featherwing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [MS1](oomp_normalized/presentation/functional_blocks.html#B14) | Feather servo interface | SCL and SDA control PWM alongside VCC, USB supply, VBAT and ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B15) | I²C and supply | SCL/SDA reach U1. VBAT and USB are separate from the servo supply. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Feather signal row | SCK, MOSI, MISO, RX, TX and GPIO contacts pass through from MS1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | PWM outputs | PWM4–7 reach this row through individual series elements alongside 5.0V and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | PWM outputs | PWM0–3 reach this row through individual series elements alongside 5.0V and ground. |
<!-- catalogue-blocks:end -->

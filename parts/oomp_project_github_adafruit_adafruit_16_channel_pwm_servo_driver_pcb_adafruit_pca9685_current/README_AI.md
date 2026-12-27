<!-- oomp:reference:start -->
# Adafruit PCA9685

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `51afc800d9ca93014bc22631733fd68a3f470ab04f4a4b9118aa65f44b0f12d9`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_pwm_adafruit` · proposed · machine · 163 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_driver_pcb_adafruit_pca9685_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | PWM 7 to 4 | Series resistors connect PWM7 through PWM4 with separate 5.0V and GND contacts. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B28) | PWM 3 to 0 | Series resistors connect PWM3 through PWM0 with separate 5.0V and GND contacts. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B29) | PWM 15 to 12 | Series resistors connect PWM15 through PWM12 with separate 5.0V and GND contacts. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B30) | PWM 11 to 8 | Series resistors connect PWM11 through PWM8 with separate 5.0V and GND contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B31) | PWM controller I²C | SDA, SCL and OE reach U1. VCC and 5.0V are distinct rails with common GND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B32) | PWM controller I²C | SDA, SCL and OE reach U1. VCC and 5.0V are distinct rails with common GND. |
<!-- catalogue-blocks:end -->

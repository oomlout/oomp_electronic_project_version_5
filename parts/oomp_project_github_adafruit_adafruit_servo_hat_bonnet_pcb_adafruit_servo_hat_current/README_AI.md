<!-- oomp:reference:start -->
# Adafruit Servo HAT

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `4d8dd4f50e8031b71e80a235686645789cc933cd29c3997f038c8443910fcf22`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_i2c_adafruit` · proposed · machine · 241 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_servo_hat_bonnet_pcb_adafruit_servo_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B9) | Pi signal access | Connect to RPI1 SCL/SDA, RXD/TXD, MOSI, MISO, SCLK, both chip selects and 16 GPIO. SCL/SDA also drive U2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Servo PWM 4-7 | U2 PWM4 to PWM7 via R11 with +5V and ground for each servo. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Servo PWM 0-3 | U2 PWM0 to PWM3 via R13 with +5V and ground for each servo. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B12) | Servo PWM 12-15 | U2 PWM12 to PWM15 via R12 with +5V and ground for each servo. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B13) | Servo PWM 8-11 | U2 PWM8 to PWM11 via R14 with +5V and ground for each servo. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B14) | Raspberry Pi host | EECLK and EEDATA reach U1. SCL/SDA drive U2. SPI, UART and GPIO pass to CONN1 with host power on RPI1. |
<!-- catalogue-blocks:end -->

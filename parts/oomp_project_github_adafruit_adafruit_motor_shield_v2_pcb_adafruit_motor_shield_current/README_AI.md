<!-- oomp:reference:start -->
# Adafruit Motor Shield

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `fbd580f4e009e17c62e3178de6c3472a68a1acb429f261ece4614ffdea92f5aa`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_driver_motor_shield_adafruit` · proposed · machine · 231 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_motor_shield_v2_pcb_adafruit_motor_shield_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CN1](oomp_normalized/presentation/functional_blocks.html#B18) | Analog fanout | AD0 to AD3 parallel the Arduino host. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B19) | Digital and bus | AD4/SDA and AD5/SCL share JP4 and U2. D8 to D13 and AREF parallel the host. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B20) | I2C pair | AD4/SDA to U$1. AD5/SCL to U$1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B21) | Spare PWM | PWM0, PWM1, PWM14 and PWM15 reach U2. |
| [SERVO1](oomp_normalized/presentation/functional_blocks.html#B22) | Servo connection | +5V to U$1. D10 to U$1. GND to IC1. |
| [SERVO2](oomp_normalized/presentation/functional_blocks.html#B23) | Servo connection | +5V to U$1. D9 to U$1. GND to IC1. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | Host supplies | VIN, +5V, +3V3, IOREF, reset and ground. Pad 8 pairs with RESERVED. |
| [U$1](oomp_normalized/presentation/functional_blocks.html#B25) | Arduino host | AD4/SDA and AD5/SCL reach U2. ICSP exposes MISO, MOSI and SCK. D9 and D10 go to servo rows. |
| [PWR0](oomp_normalized/presentation/functional_blocks.html#B26) | Motor supply link | Check jumper state before linking +12V and VIN. |
| [D0-7](oomp_normalized/presentation/functional_blocks.html#B27) | Digital fanout | D0 through D7 parallel the Arduino host. |
<!-- catalogue-blocks:end -->

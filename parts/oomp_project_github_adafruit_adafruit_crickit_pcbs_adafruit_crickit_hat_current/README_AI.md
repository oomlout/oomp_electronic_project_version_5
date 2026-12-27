<!-- oomp:reference:start -->
# Adafruit Crickit HAT

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7158208d11c6537b8e6350f7d5783d65646408a783d4c24088dee54c26417b5e`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_robotics_adafruit` · proposed · machine · 381 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [SERVO0](oomp_normalized/presentation/functional_blocks.html#B36) | Servo channels | SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B37) | Analog I/O | ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B38) | Coprocessor reset | SEESAW_RESET joins IC1, SW1 and R17. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B39) | Interrupt tap | IRQ reaches the SAMD21 at IC1. The pin has no separate return. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B40) | Pi robotics host | PI_SCL, PI_SDA, PI_RX and PI_TX reach IC1. BCLK, LRCLK and DIN feed U3. Check paired contacts and PI_5V. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B48)

Input side · IC1.39

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

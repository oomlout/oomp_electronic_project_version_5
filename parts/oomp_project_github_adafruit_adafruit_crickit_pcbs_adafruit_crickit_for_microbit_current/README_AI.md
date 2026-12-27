<!-- oomp:reference:start -->
# Adafruit Crickit for microbit

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_microbit_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_microbit_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `55743254d5595a436b63d4817cca26881669b86826b5d57645ff32e9417de0cf`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_robotics_adafruit` · proposed · machine · 368 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_for_microbit_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [SERVO0](oomp_normalized/presentation/functional_blocks.html#B42) | Servo channels | SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access. |
| [GPIO1](oomp_normalized/presentation/functional_blocks.html#B43) | Analog I/O | ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B44) | Microbit expansion | Contacts 0 through 16 repeat MB1. Check shared loads and fitted links. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B45) | Interrupt tap | IRQ reaches the SAMD21 at IC1. The pin has no separate return. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B46) | Microbit I2C | SCL and SDA repeat MB1 on the IC1 control bus. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B47) | Microbit supply | +3V and ground join MB1. D1 separates the 3.3V supply. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B55)

Input side · IC1.39

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

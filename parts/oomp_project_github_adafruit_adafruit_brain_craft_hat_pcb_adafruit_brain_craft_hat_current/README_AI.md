<!-- oomp:reference:start -->
# Adafruit Brain Craft HAT

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `05f8e8b71b6eb0becdc23ca2076f00d3f2d57abce3839bbbcca8698dff048558`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_audio_display_adafruit` · partial · machine · 386 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm IC4 reset supervisor. APX803-SAG value differs from AXP083-SAG device.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_brain_craft_hat_pcb_adafruit_brain_craft_hat_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [CONN1](oomp_normalized/presentation/functional_blocks.html#B2) | Pi signal access | RXD, TXD, I2S, I2C and TFT SPI repeat RPI1 alongside joystick, button, LED, PWM and fan controls. Use JP4 or JP5 for ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B46) | Pi rails | 3.3V, 5.0V and ground parallel the Pi header. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B47) | Pi rails | 3.3V, 5.0V and ground parallel the Pi header. |
| [RPI1](oomp_normalized/presentation/functional_blocks.html#B48) | Pi audio and display | I2S and I2C reach IC3. SPI drives TFT2. FAN reaches Q1 and UART repeats at CONN1. Check PWM0 and PWM1 loading. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B53) → [LED2](oomp_normalized/presentation/functional_blocks.html#B54) → [LED3](oomp_normalized/presentation/functional_blocks.html#B55)

Input side · CONN1.18, RPI1.29, RPI1.S29

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

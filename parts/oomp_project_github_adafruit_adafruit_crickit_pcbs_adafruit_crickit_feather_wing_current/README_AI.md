<!-- oomp:reference:start -->
# Adafruit Crickit Feather Wing

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_feather_wing_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_feather_wing_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `285c24d97dd901777f618f7441b221359e4f9729231b8fac90fc96056eb2764f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_shield_robotics_adafruit` · proposed · machine · 388 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_crickit_pcbs_adafruit_crickit_feather_wing_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [SERVO0](oomp_normalized/presentation/functional_blocks.html#B39) | Servo channels | SERVO1 through SERVO4 join IC1. Each channel has 5.0V and ground access. |
| [GPIO0](oomp_normalized/presentation/functional_blocks.html#B40) | Analog I/O | ANALOG1 through ANALOG8 reach IC1. The row provides 3.3V and ground beside the signals. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B41) | Feather power row | SCL and SDA join IC1 and MS2. Check ENABLE, USB and VBAT on separate contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B42) | Feather signal row | SCLK, MISO, MOSI, RX and TX repeat MS2. AUDIO_OUT reaches JP1. AREF, reset and 3.3V share the row. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B43) | Interrupt tap | IRQ reaches the SAMD21 at IC1. The pin has no separate return. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B44) | Audio link | The two pads expose AUDIO_OUT from the Feather and AUDIO on the amplifier side. Verify the fitted link. |
| [MS2](oomp_normalized/presentation/functional_blocks.html#B45) | Feather host | SCL and SDA reach IC1. SPI and UART repeat on JP3. JP1 exposes AUDIO_OUT. Check VBAT and USB separately. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B53)

Input side · U$4.39

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Adafruit Feather RP2040 USB Host

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `0c69c22f6d84c98b7af1686e881bec77f5b5179ffb31abec890cbb49dac32c1c`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_adafruit` · proposed · machine · 256 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Feather power row | GPIO D5/6/9-13 plus SCL/SDA shared with CONN1. Access VBAT, VBUS and regulator EN. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | Feather signal row | Reach RP2040 A0-3, RX/TX, SCK/MOSI/MISO, D4/24/25, reset, +3V3 and ground. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B18)

Input side · IC1.32

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

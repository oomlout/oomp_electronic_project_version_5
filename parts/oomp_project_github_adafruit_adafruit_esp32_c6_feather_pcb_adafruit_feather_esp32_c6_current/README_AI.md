<!-- oomp:reference:start -->
# Adafruit Feather ESP32 C6

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `6edac26fbf921a9cb2a00feddb95ab73cecac660a191306836209add4cef0c19`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_feather_adafruit` · partial · machine · 203 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Check assembly for C6 module on PICO footprint, AP2112 or RT9080 regulator.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_esp32_c6_feather_pcb_adafruit_feather_esp32_c6_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B2) | Feather bus | SCL and SDA reach the controller. Other contacts expose GPIO, EN, VBAT and VBUS. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B22) | Feather serial I/O | SCK, MOSI, MISO, RX and TX reach the controller. A0 to A3 share the row with reset.  |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B25)

Input side · JP1.1, R6.1 (100K, other side C1.1, C2.1, C7.1, C8.1, C9.1, C10.1, JP1.14, JP1.15, R1.2, U1.3, U2.5), SW1.B, SW1.B', U1.23

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

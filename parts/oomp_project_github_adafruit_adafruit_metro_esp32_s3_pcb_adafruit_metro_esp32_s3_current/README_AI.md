<!-- oomp:reference:start -->
# Adafruit Metro ESP32 S3

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `b383d093c975ac6d5799448bed4276512259f6c45850cc807a4210b7c40dd36b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_adafruit` · proposed · machine · 261 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [IOH0](oomp_normalized/presentation/functional_blocks.html#B2) | Upper digital I/O | SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground. |
| [AD0](oomp_normalized/presentation/functional_blocks.html#B26) | Analog inputs | Six analog-labelled contacts from the controller, numbered 0 to 5. |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B27) | Lower digital I/O | D2, D3, D4, D5, D6, D7, TDI_RX, TDO_TX reach the controller. RX and TX share JTAG. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B28) | Shield rails | VIN, 3.3V, ground and reset run to the shield. VHIGH is also available. |
| [X2](oomp_normalized/presentation/functional_blocks.html#B29) | JTAG debug | U5 TMS and TCK share MOSI and SCK. TDI_RX and TDO_TX share IOL0. Check SPI activity before debugging. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B30) | Shield SPI | MISO, MOSI, SCK and reset are exposed on the ICSP footprint. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | Serial console | RXD0 and TXD0 go to the ESP32 module. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B35)

Input side · U5.16

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

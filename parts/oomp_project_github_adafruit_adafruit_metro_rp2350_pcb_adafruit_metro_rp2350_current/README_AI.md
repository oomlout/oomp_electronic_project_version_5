<!-- oomp:reference:start -->
# Adafruit Metro RP2350

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `7ec0c87c21aca8df3e37072004927ee893e8dd914948c5d067c9b072481e96e5`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_adafruit` · proposed · machine · 384 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_rp2350_pcb_adafruit_metro_rp2350_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [IOH0](oomp_normalized/presentation/functional_blocks.html#B2) | Upper digital I/O | SCL and SDA share the row with D8, D9, D10, D11, D22, D23 and ground. |
| [AD0](oomp_normalized/presentation/functional_blocks.html#B35) | Analog inputs | Six analog-labelled contacts from the controller, numbered 0 to 5. |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B36) | Lower digital I/O | SW4 swaps RXD and TXD between D0 and D1. D2 to D7 reach the controller directly. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B37) | Shield rails | VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B38) | Shield SPI | MISO, MOSI, SCK and reset are exposed on the ICSP footprint. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B39) | Switch control | Switch contact shared with the T2 gate in the VIN path. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B40) | USB host | USBH_D+ and USBH_D- reach X4. T1 and PTC1 supply the power contact. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED2](oomp_normalized/presentation/functional_blocks.html#B42)

Input side · X4.26

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

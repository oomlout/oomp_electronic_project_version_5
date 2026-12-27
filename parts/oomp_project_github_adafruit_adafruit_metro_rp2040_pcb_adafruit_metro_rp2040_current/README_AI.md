<!-- oomp:reference:start -->
# Adafruit Metro RP2040

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `99659dd67fbe6871c24744ee1162ee3a3e4e3d3a1baf7f44a1a403d8e4df48dd`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_adafruit` · proposed · machine · 285 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [IOH0](oomp_normalized/presentation/functional_blocks.html#B1) | Upper digital I/O | SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground. |
| [AD0](oomp_normalized/presentation/functional_blocks.html#B24) | Analog inputs | A0 to A3 plus digital D24 and D25 go to IC2. |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B25) | Lower digital I/O | SW4 swaps RXD and TXD between D0 and D1. D2 to D7 reach the controller directly. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B26) | Shield rails | VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN. |
| [SWD0](oomp_normalized/presentation/functional_blocks.html#B27) | SWD programming | SWCLK, SWDIO and reset reach the controller. Supply and return contacts provide the reference. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B28) | Shield SPI | MISO, MOSI, SCK and reset are exposed on the ICSP footprint. X1 shares the bus. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B29) | Switch control | Switch contact shared with the T2 gate in the VIN path. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED2](oomp_normalized/presentation/functional_blocks.html#B31)

Input side · IC2.17

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Metro M4 Express Air Lift

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `3192949556b6136134b41f8dcdc312e295ae0c5f33fee93365b985f1e2d1061b`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_adafruit` · proposed · machine · 318 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_m4_express_air_lift_pcb_metro_m4_express_air_lift_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [AD0](oomp_normalized/presentation/functional_blocks.html#B23) | Analog inputs | Six analog-labelled contacts from the controller, numbered 0 to 5. |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B24) | Lower digital I/O | D0, D1, D2, D3, D4, D5, D6, D7 reach the controller. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B25) | Shield rails | VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN. |
| [IOH0](oomp_normalized/presentation/functional_blocks.html#B26) | Upper digital I/O | SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground. |
| [X2](oomp_normalized/presentation/functional_blocks.html#B27) | SWD programming | SWCLK, SWDIO and reset reach the controller. Supply and return contacts provide the reference. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B28) | Shield SPI | MISO, MOSI, SCK and reset are exposed on the ICSP footprint. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B29) | Switch control | Switch contact shared with the T2 gate in the VIN path. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B34)

Input side · U$1.49

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

<!-- oomp:reference:start -->
# Adafruit Metro M0 Express

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_metro_m0_express_pcb_adafruit_metro_m0_express_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_metro_m0_express_pcb_adafruit_metro_m0_express_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `9729d90795fe6b1490df7ad52a5701a3c46eb5594920996199ecf7941d55a54f`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_arduino_adafruit` · proposed · machine · 231 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_metro_m0_express_pcb_adafruit_metro_m0_express_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [AD0](oomp_normalized/presentation/functional_blocks.html#B21) | Analog inputs | Six analog-labelled contacts from the controller, numbered 0 to 5. |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B22) | Lower digital I/O | D0, D1, D2, D3, D4, D5, D6, D7 reach the controller. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B23) | Shield rails | VIN, 3.3V, ground and reset run to the shield. The +5V contact is separate from VIN. |
| [IOH0](oomp_normalized/presentation/functional_blocks.html#B24) | Upper digital I/O | SCL and SDA share the row with D8, D9, D10, D11, D12, D13 and ground. |
| [X2](oomp_normalized/presentation/functional_blocks.html#B25) | SWD programming | Clock shares NEOPIX and data shares RXLED. Reset, 3.3V and ground reach the controller. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B26) | Shield SPI | MISO, MOSI, SCK and reset are exposed on the ICSP footprint. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | Switch control | Switch contact shared with the T2 gate in the VIN path. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B31)

Input side · R4.1 (1K, other side C3.2, C6.2, C9.2, C13.1, C14.2, FB1.1, IC3.5, LED1.2, ON0.A, POWER0.2, POWER0.4, R1.4, R5.2, RXLED0.A, TXLED0.A, U$1.17, U$1.36, U$1.44, U2.5, U3.3, U3.7, U3.8, X2.1), TP1.P$1, U$1.45, X2.4

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

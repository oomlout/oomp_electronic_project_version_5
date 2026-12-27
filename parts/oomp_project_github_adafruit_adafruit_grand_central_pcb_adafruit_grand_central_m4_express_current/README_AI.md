<!-- oomp:reference:start -->
# Adafruit Grand Central M4 Express

[Definition](../../config/part_details/oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/working.yaml) · [Board](README.md)

Run `action_generate_board_assets.bat oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current` from the project root.

The definition owns the original source files. The generated CAD section is rebuilt from the PCB.
Edit connector_overrides above the generated section to correct a connector or supply a reviewed description.

CAD status · ready

[PCB](oomp_normalized/original_converted/working.kicad_pcb) · SHA-256 `45fd9e64887804bc814817cf5e59770d3206d24ac230c43f5698863ee6f99261`

Match evidence · current. Candidate IDs remain unverified.

Connector detection uses footprint names and references. Net descriptions are inferred unless reviewed. The CSV preserves native pin numbers and face. Dimensions follow Edge.Cuts centre lines. Use the CAD for tolerances and exact milling geometry.

[Generated file hashes](oomp_normalized/generated_reference.json)
<!-- oomp:reference:end -->


<!-- catalogue-blocks:start -->
## Functional evidence

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Pattern `board_pattern_mcu_breakout_adafruit` · proposed · machine · 398 assigned terminals.

Use `components[ref].pins[].leaf` for membership and `routing.aliases` to resolve schematic names. Routes cover whole-net segments. Inspect `issues` before reuse. No hardware validation or ideal selection.

Confirm functional roles, device identity and assembly options from the source.

Planned Pages route after publication · https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_grand_central_pcb_adafruit_grand_central_m4_express_current/functional_blocks.html

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [ANALOGH0](oomp_normalized/presentation/functional_blocks.html#B18) | Analog row | U$1 analog channels A8-15 are available here. |
| [ANALOGL0](oomp_normalized/presentation/functional_blocks.html#B19) | Analog row | U$1 analog channels A0-7 are available here. |
| [IOL0](oomp_normalized/presentation/functional_blocks.html#B20) | Low digital row | U$1 D0-7 are broken out independently from the three labelled UART pairs. |
| [POWER0](oomp_normalized/presentation/functional_blocks.html#B21) | Power row | VIN, +5V, 3.3V and ground connect to the regulator stages. Reset reaches U$1. One contact is open. |
| [UART0](oomp_normalized/presentation/functional_blocks.html#B22) | Serial expansion | Three U$1 UART TX/RX pairs with SCL/SDA also on IOH0. |
| [IOH0](oomp_normalized/presentation/functional_blocks.html#B23) | High digital row | D8-13, SCL/SDA and AREF with ground. D13 also drives L0 via R2. |
| [ICSP0](oomp_normalized/presentation/functional_blocks.html#B24) | SPI row | U$1 SCK, MISO and MOSI shared with JP2 plus reset, +5V and ground. AVR programming is unconfirmed. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | Power switch | Single PWR_SWITCH contact shared by SW1 and the gate of T2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | Parallel expansion | U$1 PCC_D0-13 with clocks and enables, SCL_1/SDA_1, SPI and SS, D22/23 and D44-49 plus +5V and ground. |
| [X2](oomp_normalized/presentation/functional_blocks.html#B27) | SWD programming | Access SAMD51PXXA U$1 via SWD clock, data and reset with 3.3V and ground. No full JTAG path established. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B29)

Input side · U$1.108

Output side · no further contact on this net
<!-- catalogue-blocks:end -->

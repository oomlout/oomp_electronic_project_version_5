# Hardware/EL_Sequencer

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **59 of 98 eligible references (60.2%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 106 footprints. The last render placed 53 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5, C6, C7 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP1, JP6, JP7, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16 | 11 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED2 | 2 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5, R7, R9 | 4 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R6 | 2 | [`electronic_resistor_0402_2000_ohm`](https://oom.lt/electronic_resistor_0402_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R12, R13, R22, R23, R24, R25 | 8 | [`electronic_resistor_0402_390_ohm`](https://oom.lt/electronic_resistor_0402_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R14, R15, R16, R17, R18, R19, R20, R21, R26, R27, R28, R29, R30, R31, R32, R33 | 16 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$5, U$6, U$7, U$8 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Battery | JST-2-SMD | No supported OOMP component family could be inferred. |
| J2 | DC-OUTPUT | JST-2-SMD | No supported OOMP component family could be inferred. |
| J3 | AC-INPUT | JST-2-SMD | No supported OOMP component family could be inferred. |
| J4 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J5 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J6 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J7 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J8 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J9 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J10 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| J11 | — | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP5 | PROG | 2X3 | No supported OOMP component family could be inferred. |
| R2 | 240 | 0603-RES | The exact normalized component is not present in the OOMP parts directory. |
| RA0 | A | AXIAL-0.4 | Component family was inferred, but package size was not. |
| RB0 | B | AXIAL-0.4 | Component family was inferred, but package size was not. |
| S1 | POWER | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | RESET | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| SJ1 | SOLDERJUMPERROUND | SJ_ROUND | No supported OOMP component family could be inferred. |
| U1 | LM317 | V-REG_DPACK | No supported OOMP component family could be inferred. |
| U2 | MIC5219-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U4-DNP0 | XBEE HEADER | XBEE-LONGPAD | No supported OOMP component family could be inferred. |
| U5 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U6 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U7 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U8 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U9 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U10 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U11 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U12 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U13 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U14 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U15 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U16 | MOC3063S | DIP8SMD | No supported OOMP component family could be inferred. |
| U17 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U18 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U19 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| U20 | Z0103MN | SOT223 | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/EL_Sequencer)


<!-- catalogue-blocks:start -->
## Functional blocks

ATMEGA328P U3 controls eight optocoupler and triac pairs. HVGND and logic GND are distinct. RA and RB have placeholders. The inverter supply and jumper states require verification.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

53 blocks · 299 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B25) | FTDI serial | TXO, FTDI_RXI via R3/R4 and DTR via R5/R6 and C5 to U3. Includes 5VUSB and returns. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B26) | Analog row | ADC2-7 from U3 with VCC and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B27) | Battery pair | VBATT and ground shared with J1. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B28) | EL channel B | U10 switched terminal and HVGND also reach J5. Verify external supply and assembly. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B29) | EL channel C | U11 switched terminal and HVGND also reach J6. Verify external supply and assembly. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B30) | EL channel D | U12 switched terminal and HVGND also reach J7. Verify external supply and assembly. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B31) | EL channel E | U17 switched terminal and HVGND also reach J8. Verify external supply and assembly. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B32) | EL channel F | U18 switched terminal and HVGND also reach J9. Verify external supply and assembly. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B33) | EL channel G | U19 switched terminal and HVGND also reach J10. Verify external supply and assembly. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B34) | EL channel H | U20 switched terminal and HVGND also reach J11. Verify external supply and assembly. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B35) | Inverter feed | INV and logic ground shared with J2. Check U1 settings and SJ1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B36) | EL supply | HV and HVGND also reach J3. Separate from logic ground. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B37) | EL channel A | U9 switched terminal and HVGND also reach J4. Verify external supply and assembly. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B38) | Radio option | U3 SPI plus CSN, IRQ and CE/SLEEP with VCC and ground for the labelled nRF24L01 option. |
| [U4-DNP0](oomp_normalized/presentation/functional_blocks.html#B49) | XBee option | DNP labelled footprint. DIN/DOUT reach TXO/RXI, DTR shares CE/SLEEP and SJ2 can link DIO3 to DTR. Includes VCC and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B52) | AVR programming | MISO, MOSI and SCK plus reset, VCC and ground reach ATMEGA328P U3 for in-system programming. |
<!-- catalogue-blocks:end -->

# hardware/RPi-WS2812-HAT_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_rpi_ws2812_hat_rpi_ws2812_hat_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_rpi_ws2812_hat_rpi_ws2812_hat_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 96 eligible references (13.5%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 56 other references. The PCB contains 104 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C7 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R10 | 4 | [`electronic_resistor_0402_3900_ohm`](https://oom.lt/electronic_resistor_0402_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_1500_ohm`](https://oom.lt/electronic_resistor_0402_1500_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 2u | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 2u | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| C8 | 2u | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| C9 | 2u | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| DIN0 | PAD-1.27X2.54_NC | PAD-1.27X2.54_NC | Component family was inferred, but package size was not. |
| DOUT0 | PAD-1.27X2.54_NC | PAD-1.27X2.54_NC | Component family was inferred, but package size was not. |
| DZ1 | Z3V6 | SOD882 | Component family was inferred, but package size was not. |
| DZ2 | Z3V6 | SOD882 | Component family was inferred, but package size was not. |
| GND0 | PAD-1.27X2.54_NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| GND.0 | PAD-1.27X2.54_NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| GROUND0 | PAD-1.27X1.27_NC | PAD-1.27X1.27_NC | No supported OOMP component family could be inferred. |
| IC1 | 24LC-I/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| IC2 | ATTINY85-MU | QFN20-PAD | No supported OOMP component family could be inferred. |
| J1 | USB-MICRO | USB-MICRO-10103594 | No supported OOMP component family could be inferred. |
| RESET0 | SW-TACTILE-TL3315 | SW_TL3315N | PCB pad count or mounting type conflicts with the inferred part. |
| RPI0 | RPI_B+-HAT | RPI-B+HAT | PCB pad count or mounting type conflicts with the inferred part. |
| RST0 | PAD-1.27X1.27_NC | PAD-1.27X1.27_NC | Component family was inferred, but package size was not. |
| UNK5V0 | PAD-1.27X2.54_NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| UNK5V.0 | PAD-1.27X2.54_NC | PAD-1.27X2.54_NC | No supported OOMP component family could be inferred. |
| W1 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W2 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W3 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W4 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W5 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W6 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W7 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W8 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W9 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W10 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W11 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W12 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W13 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W14 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W15 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W16 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W17 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W18 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W19 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W20 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W21 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W22 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W23 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W24 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W25 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W26 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W27 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W28 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W29 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W30 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W31 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W32 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W33 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W34 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W35 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W36 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W37 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W38 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W39 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W40 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W41 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W42 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W43 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W44 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W45 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W46 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W47 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W48 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W49 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W50 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W51 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W52 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W53 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W54 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W55 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W56 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W57 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W58 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W59 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W60 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W61 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W62 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W63 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| W64 | WS2812B | WS2812B | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/RPi-WS2812-HAT)

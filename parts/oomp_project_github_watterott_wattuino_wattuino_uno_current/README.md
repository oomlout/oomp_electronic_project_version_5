# hardware/Wattuino-Uno_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_wattuino_wattuino_uno_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_wattuino_wattuino_uno_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **33 of 54 eligible references (61.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C9, C10, C11, C12, C17 | 11 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C8 | 2 | [`electronic_capacitor_0402_47_pico_farad`](https://oom.lt/electronic_capacitor_0402_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C18, C19, C20 | 3 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| L0 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R10, R12 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R6, R7, R8, R9 | 6 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0402_27_ohm`](https://oom.lt/electronic_resistor_0402_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RX0, TX0 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ARD1 | A-UNO_ISP-BRD | A-UNO-ISP | No supported OOMP component family could be inferred. |
| C13 | 4u | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C14 | 4u | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C15 | 4u | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C16 | 4u | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | 1N4148 | SOD110 | Component family was inferred, but package size was not. |
| D2 | D_SCHOTTKY-SS14 | SMA_DO214AC | Component family was inferred, but package size was not. |
| IC1 | ATMEGA328-PU | DIL28 | No supported OOMP component family could be inferred. |
| IC2 | FT231XQ | QFN20-PAD | No supported OOMP component family could be inferred. |
| IC3 | LDO-TS1117CW-5V | SOT223 | No supported OOMP component family could be inferred. |
| IC4 | LDO-TS9011-3V3 | SOT23 | No supported OOMP component family could be inferred. |
| J1 | DC-JACK | DC-JACK | No supported OOMP component family could be inferred. |
| J2 | USB-B-H | USB-B-H | No supported OOMP component family could be inferred. |
| J3 | USB-MICRO | USB-MICRO-10103594 | No supported OOMP component family could be inferred. |
| J-I2C0 | JST_PH_4B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| L1 | 10u | C0603 | No supported OOMP component family could be inferred. |
| Q1 | 16MHz | CRYSTAL_32X13 | Component family was inferred, but package size was not. |
| RST1 | SW-TACTILE-PTS840P | SW_PTS840P | PCB pad count or mounting type conflicts with the inferred part. |
| RST2 | SW-TACTILE-TL3315 | SW_TL3315N | PCB pad count or mounting type conflicts with the inferred part. |
| T2 | MOSFET-P-SOT23 | SOT23 | Component family was inferred, but package size was not. |
| T3 | MOSFET-N-SOT23 | SOT23 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/Wattuino)

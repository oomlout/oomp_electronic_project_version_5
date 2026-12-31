# hardware/prototypes/senseBox-MCU_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_sense_box_mcu_sense_box_mcu_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_sense_box_mcu_sense_box_mcu_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **73 of 104 eligible references (70.2%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 67 other references. The PCB contains 115 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C7, C8, C9, C10, C11, C20, C22, C23, C24, C25, C26, C27 | 14 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C6, C16, C17, C21 | 5 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0402_12_pico_farad`](https://oom.lt/electronic_capacitor_0402_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C14, C15, C18, C19, C28, C29 | 6 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4, D5, D6, D7, D8, D9 | 6 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R6, R8, R9, R10, R15, R17, R19, R26, R27, R35, R36, R37, R38 | 15 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R7, R16, R34 | 6 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12, R13, R18, R20, R21, R22, R28, R29, R30, R31, R32, R33 | 13 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14, R23 | 2 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R24 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R25 | 1 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | D_ESD5V3U2U-03F | SOT723 | Component family was inferred, but package size was not. |
| D2 | ESD5Z5.0T1G | SOD523 | Component family was inferred, but package size was not. |
| IC1 | ATSAMD21G18A-MU | QFN48-PAD | No supported OOMP component family could be inferred. |
| IC2 | ATECC508A-MAHDA-S | UDFN8 | No supported OOMP component family could be inferred. |
| IC3 | 74244PWLVC | TSSOP20 | No supported OOMP component family could be inferred. |
| IC4 | VREG-AP2111H-3V3 | SOT223 | No supported OOMP component family could be inferred. |
| IC5 | 74244PWLVC | TSSOP20 | No supported OOMP component family could be inferred. |
| J1 | JST4-B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| J2 | JST4-B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| J3 | JST4-B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| J4 | JST4-B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| J5 | JST4-B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| J6 | JST4-B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| J7 | JST4-B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| J8 | JST4-B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| PWR0 | JST2-B2B-PH-K | JST_B2B-PH-K | No supported OOMP component family could be inferred. |
| Q1 | 32.768KHz | CRYSTAL_ZM315 | Component family was inferred, but package size was not. |
| RESET0 | SW-TACTILE-PTS840P | PTS840P | PCB pad count or mounting type conflicts with the inferred part. |
| SD0 | SD-CARD-MSD50 | SD_5031821853 | No supported OOMP component family could be inferred. |
| SWD0 | SWD-2X5-SMD | SWD-2X5_SMD | No supported OOMP component family could be inferred. |
| T1 | P-Chn | SOT23 | Component family was inferred, but package size was not. |
| T2 | P-Chn | SOT23 | Component family was inferred, but package size was not. |
| T3 | P-Chn | SOT23 | Component family was inferred, but package size was not. |
| T4 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T5 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T6 | P-Chn | SOT23 | Component family was inferred, but package size was not. |
| T7 | P-Chn | SOT23 | Component family was inferred, but package size was not. |
| U1 | BMX055 | BMX055 | No supported OOMP component family could be inferred. |
| USB0 | USB-MICROB-2 | USB-MICROB-10118194 | No supported OOMP component family could be inferred. |
| XBEE1 | XBEE-TP | XBEE_TP | No supported OOMP component family could be inferred. |
| XBEE2 | XBEE-TP | XBEE_TP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/senseBox-MCU)

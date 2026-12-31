# hardware/senseBox-MCU_mini_v11

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_sense_box_mcu_sense_box_mcu_mini_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_sense_box_mcu_sense_box_mcu_mini_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **66 of 97 eligible references (68.0%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 63 other references. The PCB contains 107 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C6, C7, C11, C12, C22 | 8 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C9, C16, C17, C18 | 5 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C10, C13, C20, C21, C23, C24 | 7 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C14, C15 | 2 | [`electronic_capacitor_0402_12_pico_farad`](https://oom.lt/electronic_capacitor_0402_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D7, D16, D20 | 4 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R22, R34, R43 | 7 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R11, R24, R25, R26, R30, R31 | 7 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R19 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R10, R15, R17, R38, R39, R41, R42, R46, R47 | 10 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R12, R13, R14, R16, R18, R20, R32, R33, R37, R40 | 11 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | WS2812B | WS2812B | Component family was inferred, but package size was not. |
| D5 | D_ESD5V3U2U-03F | SOT723 | Component family was inferred, but package size was not. |
| D6 | ESD5Z3.3T1G | SOD523 | Component family was inferred, but package size was not. |
| D9 | D_BAT30S | SOT323 | Component family was inferred, but package size was not. |
| D10 | D_BAT30S | SOT323 | Component family was inferred, but package size was not. |
| D11 | D_BAT30S | SOT323 | Component family was inferred, but package size was not. |
| D12 | D_BAT30S | SOT323 | Component family was inferred, but package size was not. |
| IC2 | ATSAMD21G18A-MU | QFN48-PAD | No supported OOMP component family could be inferred. |
| IC4 | MAX8XX-809R | SOT23 | No supported OOMP component family could be inferred. |
| IC5 | 74244PWLVC | TSSOP20 | No supported OOMP component family could be inferred. |
| IC6 | VREG-TS9011-3V3 | SOT23 | No supported OOMP component family could be inferred. |
| J1 | USB-C-S | USB-C-S | Component family was inferred, but package size was not. |
| J2 | JST4-SM04B-SRSS-TB | JST_SM04B-SRSS-TB | No supported OOMP component family could be inferred. |
| J4 | JST4-SM04B-SRSS-TB | JST_SM04B-SRSS-TB | No supported OOMP component family could be inferred. |
| J5 | JST4-SM04B-SRSS-TB | JST_SM04B-SRSS-TB | No supported OOMP component family could be inferred. |
| J12 | JST4-SM04B-SRSS-TB | JST_SM04B-SRSS-TB | No supported OOMP component family could be inferred. |
| J13 | JST4-SM04B-SRSS-TB | JST_SM04B-SRSS-TB | No supported OOMP component family could be inferred. |
| J16 | SWD-1X5-SMDNC | SWD-1X5_SMDNC | No supported OOMP component family could be inferred. |
| L1 | BLM18PG221SH1D | C0603 | No supported OOMP component family could be inferred. |
| Q1 | 32.768KHz | CRYSTAL_ZM315 | Component family was inferred, but package size was not. |
| SD1 | SD-CARD-MSD47 | SD_47309XXXX | No supported OOMP component family could be inferred. |
| SW1 | PTS645SH50SMTR92-Grey | PTS840P | No supported OOMP component family could be inferred. |
| SW2 | PTS645SK50SMTR92-Red | PTS840P | No supported OOMP component family could be inferred. |
| T1 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T2 | P-Chn | SOT23 | Component family was inferred, but package size was not. |
| T3 | MOSFET-N-SOT23 | SOT23 | Component family was inferred, but package size was not. |
| T4 | P-Chn | SOT23 | Component family was inferred, but package size was not. |
| T5 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T6 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T7 | P-Chn | SOT23 | Component family was inferred, but package size was not. |
| XBEE1 | XBEE-SMDTP | XBEE_SMD_TP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/senseBox-MCU)

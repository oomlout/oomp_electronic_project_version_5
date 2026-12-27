# Hardware/XBEE3_Thing_Plus

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **25 of 35 eligible references (71.4%)**. Those matches cover 16 distinct catalogue entries. The matcher excluded 109 other references. The PCB contains 111 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C19 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| R1, R3, R4, R9 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10_ohm`](https://oom.lt/electronic_resistor_0603_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R7 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 1A/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J4 | JST_2MM_MALE | JST-2-SMD | No supported OOMP component family could be inferred. |
| J5 | USB_MICRO-B_HALF_PTH_MILL | USB-MICROB-PTH-MILL | No supported OOMP component family could be inferred. |
| Q1 | 2.5A/30V | SOT23-3@1 | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| S2 | 5 | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U1 | XBEE3_Micro | XBEE3 | No supported OOMP component family could be inferred. |
| U2 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | AP2112K-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | CP210X | QFN24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/XBee3_Thing_Plus)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [xbee](../../navigation/board_pattern/mcu_breakout/xbee/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/xbee/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="XBEE3 Thing Plus modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Programming](#programming-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LiPo charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_e4681c/README.md) | U2 MCP73831 (unmatched) · [R6 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/programming/reset/sparkfun/spar_e4681c/README.md) | S1 RESET (unmatched) · [R5 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B22 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_e4681c/README.md) | [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Input supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [source_selection](../../navigation/functional_block/power_supply/source_selection/README.md) / [sparkfun](../../navigation/functional_block/power_supply/source_selection/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/power_supply/source_selection/sparkfun/spar_e4681c/README.md) | Q1 2.5A/30V (unmatched) · [D2 1A/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B7 · AP2112K-3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_e4681c/README.md) | U3 AP2112K-3.3V (unmatched) · [C10 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_80ec79/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_16af89_b25](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_16af89_b25/README.md) | [C19 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_16af89](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_16af89/README.md) | [C6 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/indicator/activity/sparkfun/spar_e4681c/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_ac050a](../../navigation/functional_block/indicator/status/power/sparkfun/spar_ac050a/README.md) | [D4 RED](https://oom.lt/electronic_led_0603_red) · [R9 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_e4681c_b6](../../navigation/functional_block/indicator/activity/sparkfun/spar_e4681c_b6/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_16af89](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_16af89/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/analog/resistor/sparkfun/spar_e4681c/README.md) | [R2 10](https://oom.lt/electronic_resistor_0603_10_ohm) |
| [B10 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_e4681c_b10](../../navigation/functional_block/analog/resistor/sparkfun/spar_e4681c_b10/README.md) | [R8 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Radio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/communication/radio/sparkfun/spar_e4681c/README.md) | U1 XBEE3_Micro (unmatched) |
| [B12 · Cp2102](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2102](../../navigation/functional_block/communication/usb_uart/cp2102/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/cp2102/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/communication/usb_uart/cp2102/sparkfun/spar_e4681c/README.md) | U4 CP210X (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_268023](../../navigation/functional_block/connector/battery/sparkfun/spar_268023/README.md) | J4 JST_2MM_MALE (unmatched) |
| [B14 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/connector/header/sparkfun/spar_e4681c/README.md) | [J1 CONN_12SM_SQ_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B15 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_e4681c_b15](../../navigation/functional_block/connector/header/sparkfun/spar_e4681c_b15/README.md) | [J2 CONN_161X16_SM_SQ_NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B16 · Qwiic](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_e4681c/README.md) | [J3 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B17 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/connector/usb/sparkfun/spar_e4681c/README.md) | J5 USB_MICRO-B_HALF_PTH_MILL (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_e4681c](../../navigation/functional_block/input/switch/sparkfun/spar_e4681c/README.md) | S2 5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 takes EN, battery, USB supply and digital lines. J2 takes reset, SPI and analog inputs. J3 pin 3 reaches D11 and pin 4 reaches D1. The serial bridge shares D6, D8, D13 and D14.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 162 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B14) | Digital I/O | Connect external digital inputs or outputs · Exposes D1, D7, D8, D9, D10, D11, D12 and more · connects to U1 XBEE3_Micro / J3 QWIIC_CONNECTORJS-1MM |
| [J2](oomp_normalized/presentation/functional_blocks.html#B15) | SPI access | Access the synchronous serial bus · Exposes 3.3V, A0, A2, A3, D4, D5, D6 and more · connects to U1 XBEE3_Micro / U4 CP210X |
<!-- catalogue-blocks:end -->

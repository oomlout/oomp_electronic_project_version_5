# Hardware/ESP32_Thing_Plus_UFL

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

OOMP matched **23 of 34 eligible references (67.6%)**. Those matches cover 15 distinct catalogue entries. The matcher excluded 113 other references. The PCB contains 112 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C6, C19 | 3 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C10 | 2 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R7, R17, R18 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_22000_ohm`](https://oom.lt/electronic_resistor_0402_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_33000_ohm`](https://oom.lt/electronic_resistor_0402_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D2 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| J5 | USB_MICRO-B_HALF_PTH_MILL | USB-MICROB-PTH-MILL | No supported OOMP component family could be inferred. |
| JP2 | LiPo | JST-2-SMD | Component family was inferred, but package size was not. |
| Q1 | 2.5A/30V | SOT23-3@1 | Component family was inferred, but package size was not. |
| Q2 | MBT3904DW1T1 | SC70-6 | Component family was inferred, but package size was not. |
| S1 | RESET | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| S2 | 0 | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| U1 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | AP2112K-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | CP210X | QFN24 | No supported OOMP component family could be inferred. |
| U5 | ESP-WROOM-32EU | ESP-WROOM-32EU-NARROW | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ESP32_Thing_Plus_U.FL)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [wireless](../../navigation/board_pattern/mcu_breakout/wireless/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/wireless/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ESP32 Thing Plus UFL modules">](oomp_normalized/presentation/module_square.svg)

[Battery](#battery-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Cell charger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [mcp73831](../../navigation/functional_block/battery/charger/mcp73831/README.md) / [sparkfun](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/README.md) / [spar_c6839c](../../navigation/functional_block/battery/charger/mcp73831/sparkfun/spar_c6839c/README.md) | U1 MCP73831 (unmatched) · [R6 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c6839c](../../navigation/functional_block/indicator/activity/sparkfun/spar_c6839c/README.md) | [D3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c6839c_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_c6839c_b3/README.md) | [D1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ESP-WROOM-32EU](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [esp32](../../navigation/functional_block/controller/module/esp32/README.md) / [sparkfun](../../navigation/functional_block/controller/module/esp32/sparkfun/README.md) / [spar_0fbcce](../../navigation/functional_block/controller/module/esp32/sparkfun/spar_0fbcce/README.md) | U5 ESP-WROOM-32EU (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · AP2112K-3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_0fbcce](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_0fbcce/README.md) | U3 AP2112K-3.3V (unmatched) · [C10 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C7 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_91f4a3](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_91f4a3/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_16a614](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_16a614/README.md) | [C3 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_16a614_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_16a614_b9/README.md) | [C19 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_16a614_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_16a614_b10/README.md) | [C6 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B8 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_16a614](../../navigation/functional_block/analog/diode/sparkfun/spar_16a614/README.md) | [D2 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_1e04fb](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_1e04fb/README.md) | [R8 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_0fbcce](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_0fbcce/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_c6839c_b9](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_c6839c_b9/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_16af89](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_16af89/README.md) | [R7 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_16a614_b20](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_16a614_b20/README.md) | [R9 33k](https://oom.lt/electronic_resistor_0402_33000_ohm) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_c6839c_b13](../../navigation/functional_block/analog/resistor/sparkfun/spar_c6839c_b13/README.md) | [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_c6839c_b14](../../navigation/functional_block/analog/resistor/sparkfun/spar_c6839c_b14/README.md) | [R18 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_16a614_b25](../../navigation/functional_block/analog/resistor/sparkfun/spar_16a614_b25/README.md) | [R5 22k](https://oom.lt/electronic_resistor_0402_22000_ohm) |
| [B17 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_16a614](../../navigation/functional_block/analog/transistor/sparkfun/spar_16a614/README.md) | Q1 2.5A/30V (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Cp2102](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2102](../../navigation/functional_block/communication/usb_uart/cp2102/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/cp2102/sparkfun/README.md) / [spar_0fbcce](../../navigation/functional_block/communication/usb_uart/cp2102/sparkfun/spar_0fbcce/README.md) | U4 CP210X (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Thing Plus I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_c6839c](../../navigation/functional_block/connector/header/sparkfun/spar_c6839c/README.md) | [J2 CONN_12SM_SQ_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B20 · Thing Plus SPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_0fbcce](../../navigation/functional_block/connector/header/sparkfun/spar_0fbcce/README.md) | [J4 CONN_161X16_SM_SQ_NOSILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B21 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_113898](../../navigation/functional_block/connector/jst/sparkfun/spar_113898/README.md) | JP2 LiPo (unmatched) |
| [B22 · Qwiic](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [qwiic](../../navigation/functional_block/connector/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/qwiic/sparkfun/README.md) / [spar_c6839c](../../navigation/functional_block/connector/qwiic/sparkfun/spar_c6839c/README.md) | [J3 QWIIC_CONNECTORJS-1MM](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) |
| [B23 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_c6839c](../../navigation/functional_block/connector/usb/sparkfun/spar_c6839c/README.md) | J5 USB_MICRO-B_HALF_PTH_MILL (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_16a614](../../navigation/functional_block/input/switch/sparkfun/spar_16a614/README.md) | S2 0 (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Boot control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot_control](../../navigation/functional_block/programming/boot_control/README.md) / [sparkfun](../../navigation/functional_block/programming/boot_control/sparkfun/README.md) / [spar_c6839c](../../navigation/functional_block/programming/boot_control/sparkfun/spar_c6839c/README.md) | Q2 MBT3904DW1T1 (unmatched) |
| [B28 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_16a614](../../navigation/functional_block/programming/reset/sparkfun/spar_16a614/README.md) | S1 RESET (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fbcce&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_16a614_b48](../../navigation/functional_block/test/contact/sparkfun/spar_16a614_b48/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CP210X drives DTR and RTS into the Q2 boot circuit. J3 shares SCL and SDA with J2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

29 blocks · 188 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B19) | Thing Plus I/O | SCL and SDA also reach J3. Numbered I/O, EN, V_BATT and V_USB share this row. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B20) | Thing Plus SPI | A0 to A5, CHIP_PU, CIPO, COPI and SCK with GPIO16, 17 and 21. |
<!-- catalogue-blocks:end -->

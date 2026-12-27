# Hardware/Serial-Basic-CH340C

[Functional blocks](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/functional_blocks.html) · [Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 14 eligible references (85.7%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 43 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED2 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R4 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R6 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U5 | 1 | [`electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | CONN_06SMD-FEMALE-V2 | 1X06-SMD-FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| J2 | USB_C16PIN | USB-C-16P | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Serial_Basic_Breakout-CH340C)

<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/functional_blocks.html)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Serial Basic CH340C modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Communication](#communication-blocks) | [Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB-C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_c](../../navigation/functional_block/connector/usb/type_c/README.md) / [dual_rd](../../navigation/functional_block/connector/usb/type_c/dual_rd/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/type_c/dual_rd/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/connector/usb/type_c/dual_rd/sparkfun/serial_basic/README.md) / [spar_d44969](../../navigation/functional_block/connector/usb/type_c/dual_rd/sparkfun/serial_basic/spar_d44969/README.md) | [J2 ](https://oom.lt/electronic_connector_usb_c_surface_mount_16_pin) (candidate) · [R4 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R1 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |
| [B3 · Serial header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [uart_six](../../navigation/functional_block/connector/header/uart_six/README.md) / [sparkfun](../../navigation/functional_block/connector/header/uart_six/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/connector/header/uart_six/sparkfun/serial_basic/README.md) / [spar_d44969](../../navigation/functional_block/connector/header/uart_six/sparkfun/serial_basic/spar_d44969/README.md) | J1  (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · CH340C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340c](../../navigation/functional_block/communication/usb_uart/ch340c/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ch340c/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/communication/usb_uart/ch340c/sparkfun/serial_basic/README.md) / [spar_d44969](../../navigation/functional_block/communication/usb_uart/ch340c/sparkfun/serial_basic/spar_d44969/README.md) | [U5 CH340C](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) · [C9 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · AP2112K](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/sparkfun/serial_basic/README.md) / [spar_14050](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/sparkfun/serial_basic/spar_14050/README.md) | [U1 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B5 · VCC select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [three_pad](../../navigation/functional_block/power_supply/rail_selector/three_pad/README.md) / [trace](../../navigation/functional_block/power_supply/rail_selector/three_pad/trace/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_selector/three_pad/trace/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/power_supply/rail_selector/three_pad/trace/sparkfun/serial_basic/README.md) / [spar_d44969](../../navigation/functional_block/power_supply/rail_selector/three_pad/trace/sparkfun/serial_basic/spar_d44969/README.md) | JP1 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Activity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [dual](../../navigation/functional_block/indicator/activity/dual/README.md) / [direct](../../navigation/functional_block/indicator/activity/dual/direct/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/dual/direct/sparkfun/README.md) / [serial_basic](../../navigation/functional_block/indicator/activity/dual/direct/sparkfun/serial_basic/README.md) / [spar_d44969](../../navigation/functional_block/indicator/activity/dual/direct/sparkfun/serial_basic/spar_d44969/README.md) | [LED2 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [LED1 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
<!-- square:end -->

# hardware/ADXL345_Eval_Board-v11

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 35 eligible references (71.4%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 38 footprints. The last render placed 19 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C3, C5, C6, C7, C8, C9, C10, C12 | 8 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED2, LED3 | 3 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7, R8 | 3 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_sensor_accelerometer_lga_14_analog_devices_adxl345`](https://oom.lt/electronic_sensor_accelerometer_lga_14_analog_devices_adxl345) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| U$4, U$5, U$6, U$7 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | AA Battery | BATTERY-AA | No supported OOMP component family could be inferred. |
| BAT2 | AA Battery | BATTERY-AA | No supported OOMP component family could be inferred. |
| C11 | 4.7uF | EIA7343 | Component family was inferred, but package size was not. |
| IC1 | FT232RLSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| S1 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S3 | Power Switch | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | ATMEGA168 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U3 | USD-SOCKETNEW | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |
| U4 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| X1 | USBSMD | USB-MINIB | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ADXL345_Eval)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_evaluation](../../navigation/board_pattern/sensor_evaluation/README.md) / [accelerometer](../../navigation/board_pattern/sensor_evaluation/accelerometer/README.md) / [sparkfun](../../navigation/board_pattern/sensor_evaluation/accelerometer/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ADXL345 Eval Board v11 modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/programming/reset/sparkfun/spar_ca26dd/README.md) | S1 TAC_SWITCHSMD (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C12 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/programming/isp/sparkfun/spar_ca26dd/README.md) | U4 AVR_SPI_PRG_6PTH (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/indicator/activity/sparkfun/spar_ca26dd/README.md) | [LED1 LED0603](https://oom.lt/electronic_led_0603) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_ca26dd_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_ca26dd_b3/README.md) | [LED2 LED0603](https://oom.lt/electronic_led_0603) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_ca26dd_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_ca26dd_b4/README.md) | [LED3 LED0603](https://oom.lt/electronic_led_0603) · [R8 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA168](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega168](../../navigation/functional_block/controller/microcontroller/atmega168/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega168/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/controller/microcontroller/atmega168/sparkfun/spar_ca26dd/README.md) | U1 ATMEGA168 (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ADXL345](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [adxl345](../../navigation/functional_block/sensor/motion/adxl345/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/adxl345/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/sensor/motion/adxl345/sparkfun/spar_ca26dd/README.md) | [U2 ADXL345](https://oom.lt/electronic_sensor_accelerometer_lga_14_analog_devices_adxl345) · [C4 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/analog/capacitor/sparkfun/spar_ca26dd/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_ca26dd_b8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_ca26dd_b8/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_ca26dd_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_ca26dd_b9/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_ca26dd_b10](../../navigation/functional_block/analog/capacitor/sparkfun/spar_ca26dd_b10/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_ca26dd_b11](../../navigation/functional_block/analog/capacitor/sparkfun/spar_ca26dd_b11/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_ca26dd_b12](../../navigation/functional_block/analog/capacitor/sparkfun/spar_ca26dd_b12/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_ca26dd_b13](../../navigation/functional_block/analog/capacitor/sparkfun/spar_ca26dd_b13/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Holder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/battery/holder/sparkfun/spar_ca26dd/README.md) | BAT1 AA Battery (unmatched) |
| [B15 · Holder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_ca26dd_b15](../../navigation/functional_block/battery/holder/sparkfun/spar_ca26dd_b15/README.md) | BAT2 AA Battery (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Ft232](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/spar_ca26dd/README.md) | IC1 FT232RLSSOP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/connector/header/sparkfun/spar_ca26dd/README.md) | [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B18 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ca26dd_b18](../../navigation/functional_block/connector/header/sparkfun/spar_ca26dd_b18/README.md) | [JP2 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B19 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_ca26dd_b19](../../navigation/functional_block/connector/header/sparkfun/spar_ca26dd_b19/README.md) | [JP1 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B20 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/connector/usb/sparkfun/spar_ca26dd/README.md) | X1 USBSMD (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/memory/removable/sparkfun/spar_ca26dd/README.md) | U3 USD-SOCKETNEW (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_ca26dd/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_ca26dd_b23](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_ca26dd_b23/README.md) | C11 4.7uF (unmatched) |
| [B24 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ca26dd&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_ca26dd](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_ca26dd/README.md) | S3 Power Switch (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 exposes the SD SPI bus and reset. ADXL345 has separate SPI and two interrupts. JP2 takes serial, JP1 exposes PB and PC lines. C12 couples DTR to reset.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 155 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Binary Eagle source. Exported schematic and copper only, original terminal groups unverified. | Binary Eagle. Recheck the original schematic and board terminal groups.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | Power rails | Exposes GND, RAW |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B18) | UART serial | Connect serial transmit and receive lines · Exposes GND, RX-I, TX-O, VCC · connects to IC1 FT232RLSSOP / U1 ATMEGA168 |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | Connect external digital inputs or outputs · Exposes GND, PB0, PB1, PC4, PC5, PC6, PC7 and more · connects to U1 ATMEGA168 |
<!-- catalogue-blocks:end -->

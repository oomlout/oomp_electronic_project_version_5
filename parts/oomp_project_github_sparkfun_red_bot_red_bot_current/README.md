# Hardware/RedBot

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

OOMP matched **30 of 62 eligible references (48.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 53 other references. The PCB contains 69 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C4, C5, C6, C7 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4, D5, D6 | 4 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP14, JP15, JP16 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R9, R10, R11, R12, R13 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R7, R8 | 7 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C8 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C9 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | B340A | SMA-DIODE | Component family was inferred, but package size was not. |
| D2 | B340A | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | 1x3 RA Female .1" | 1X03_SMD_RA_FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP2 | 1x3 RA Female .1" | 1X03_SMD_RA_FEMALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP3 | 5.5x2.1mm Barrel | POWER_JACK_SMD | No supported OOMP component family could be inferred. |
| JP4 | USB-B | USB-MINIB | No supported OOMP component family could be inferred. |
| JP5 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| JP6 | M05X2NO_SILK | 2X5_NOSILK | No supported OOMP component family could be inferred. |
| JP7 | M05X2NO_SILK | 2X5_NOSILK | No supported OOMP component family could be inferred. |
| JP8 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP9 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP10 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP11 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP12 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| JP13 | M03X2SMT | 2X3_SMT_POSTS | No supported OOMP component family could be inferred. |
| MOD1 | XBEE-1B3 | XBEE-SMD | No supported OOMP component family could be inferred. |
| Q1 | IRF7509 | MSOP8 | Component family was inferred, but package size was not. |
| S1 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| S4 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S5 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328P | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | TB6612FNG | SSOP24 | No supported OOMP component family could be inferred. |
| U3 | MIC5219 5V | SOT23-5 | No supported OOMP component family could be inferred. |
| U4 | MIC5219 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | FT232RLSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U6 | 7408SE | SOT353 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RedBot)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_red_bot_red_bot_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [robot](../../navigation/board_pattern/controller/robot/README.md) / [sparkfun](../../navigation/board_pattern/controller/robot/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Red Bot modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Drive](#drive-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Logic](#logic-blocks) | [Programming](#programming-blocks) | [Protection](#protection-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/indicator/activity/sparkfun/spar_6b5ee6/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_6b5ee6_b2](../../navigation/functional_block/indicator/activity/sparkfun/spar_6b5ee6_b2/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_6b5ee6_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_6b5ee6_b3/README.md) | [D5 GREEN](https://oom.lt/electronic_led_0603_green) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/indicator/status/power/sparkfun/spar_6b5ee6/README.md) | [D6 GREEN](https://oom.lt/electronic_led_0603_green) · [R8 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA328P](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_6b5ee6/README.md) | U1 ATMEGA328P (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · TB6612FNG](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tb6612](../../navigation/functional_block/drive/motor/tb6612/README.md) / [sparkfun](../../navigation/functional_block/drive/motor/tb6612/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/drive/motor/tb6612/sparkfun/spar_6b5ee6/README.md) | U2 TB6612FNG (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · MIC5219 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/spar_6b5ee6/README.md) | U4 MIC5219 3.3V (unmatched) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B8 · MIC5219 5V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5219](../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/README.md) / [spar_6b5ee6_b8](../../navigation/functional_block/power_supply/linear_regulator/mic5219/sparkfun/spar_6b5ee6_b8/README.md) | U3 MIC5219 5V (unmatched) · [C9 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_73e883](../../navigation/functional_block/analog/capacitor/sparkfun/spar_73e883/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_6b5ee6/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/analog/diode/sparkfun/spar_6b5ee6/README.md) | D1 B340A (unmatched) |
| [B12 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_6b5ee6_b12](../../navigation/functional_block/analog/diode/sparkfun/spar_6b5ee6_b12/README.md) | D2 B340A (unmatched) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6b5ee6/README.md) | [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_6b5ee6_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_6b5ee6_b14/README.md) | [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/analog/resistor/sparkfun/spar_6b5ee6/README.md) | [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_6b5ee6_b16](../../navigation/functional_block/analog/resistor/sparkfun/spar_6b5ee6_b16/README.md) | [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B17 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_6b5ee6_b17](../../navigation/functional_block/analog/resistor/sparkfun/spar_6b5ee6_b17/README.md) | [R9 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B18 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_6b5ee6_b18](../../navigation/functional_block/analog/resistor/sparkfun/spar_6b5ee6_b18/README.md) | [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B19 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_6b5ee6_b19](../../navigation/functional_block/analog/resistor/sparkfun/spar_6b5ee6_b19/README.md) | [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B20 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_6b5ee6_b20](../../navigation/functional_block/analog/resistor/sparkfun/spar_6b5ee6_b20/README.md) | [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B21 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_bef3a8](../../navigation/functional_block/analog/transistor/sparkfun/spar_bef3a8/README.md) | Q1 IRF7509 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/clock/crystal/sparkfun/spar_6b5ee6/README.md) | Y1 16MHz (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Ft232](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [sparkfun](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/communication/usb_uart/ft232/sparkfun/spar_6b5ee6/README.md) | U5 FT232RLSSOP (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/connector/contact/sparkfun/spar_6b5ee6/README.md) | JP3 5.5x2.1mm Barrel (unmatched) |
| [B25 · Battery supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/connector/header/sparkfun/spar_6b5ee6/README.md) | [JP16 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B26 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6/README.md) | JP1 1x3 RA Female .1" (unmatched) |
| [B27 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b27](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b27/README.md) | JP2 1x3 RA Female .1" (unmatched) |
| [B28 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b28](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b28/README.md) | [JP14 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B29 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b29](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b29/README.md) | [JP15 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B30 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b30](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b30/README.md) | JP10 M03X2SMT (unmatched) |
| [B31 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b31](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b31/README.md) | JP11 M03X2SMT (unmatched) |
| [B32 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b32](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b32/README.md) | JP12 M03X2SMT (unmatched) |
| [B33 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b33](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b33/README.md) | JP13 M03X2SMT (unmatched) |
| [B34 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b34](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b34/README.md) | JP8 M03X2SMT (unmatched) |
| [B35 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b35](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b35/README.md) | JP9 M03X2SMT (unmatched) |
| [B36 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b36](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b36/README.md) | JP6 M05X2NO_SILK (unmatched) |
| [B37 · Io](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [sparkfun](../../navigation/functional_block/connector/header/io/sparkfun/README.md) / [spar_6b5ee6_b36](../../navigation/functional_block/connector/header/io/sparkfun/spar_6b5ee6_b36/README.md) | JP7 M05X2NO_SILK (unmatched) |
| [B38 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [isp](../../navigation/functional_block/connector/header/isp/README.md) / [sparkfun](../../navigation/functional_block/connector/header/isp/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/connector/header/isp/sparkfun/spar_6b5ee6/README.md) | JP5 AVR_SPI_PRG_6PTH (unmatched) |
| [B39 · Xbee](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [xbee](../../navigation/functional_block/connector/header/xbee/README.md) / [sparkfun](../../navigation/functional_block/connector/header/xbee/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/connector/header/xbee/sparkfun/spar_6b5ee6/README.md) | MOD1 XBEE-1B3 (unmatched) |
| [B40 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/connector/usb/sparkfun/spar_6b5ee6/README.md) | JP4 USB-B (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/input/switch/sparkfun/spar_6b5ee6/README.md) | S1 DPDT (unmatched) |
| [B42 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_6b5ee6_b42](../../navigation/functional_block/input/switch/sparkfun/spar_6b5ee6_b42/README.md) | S2 DPDT (unmatched) |
| [B43 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_6b5ee6_b43](../../navigation/functional_block/input/switch/sparkfun/spar_6b5ee6_b43/README.md) | S3 DPDT (unmatched) |
| [B44 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_6b5ee6_b44](../../navigation/functional_block/input/switch/sparkfun/spar_6b5ee6_b44/README.md) | S4 TAC_SWITCHSMD (unmatched) |
| [B45 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_bef3a8](../../navigation/functional_block/input/switch/sparkfun/spar_bef3a8/README.md) | S5 TAC_SWITCHSMD (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B46 · And](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [and](../../navigation/functional_block/logic/and/README.md) / [sparkfun](../../navigation/functional_block/logic/and/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/logic/and/sparkfun/spar_6b5ee6/README.md) | U6 7408SE (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B47 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_6b5ee6](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_6b5ee6/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B48 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bef3a8&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_bef3a8](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_bef3a8/README.md) | F1 PTCSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 drives left and right motors. U6 combines FTDI_DTR and XBEE_DIO3. Check V_GATED and the SERVO_4/MOSI shared pin.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

48 blocks · 296 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP16](oomp_normalized/presentation/functional_blocks.html#B25) | Battery supply | GND to MOD1. V_BATT to U2. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B26) | Motor output | L01 to U2. L02 to U2. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B27) | Motor output | R01 to U2. R02 to U2. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | Motor output | R01 to U2. R02 to U2. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B29) | Motor output | L01 to U2. L02 to U2. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B30) | Serial sensors | SENSOR_0/SW_TXO and SENSOR_1/SW_RXI reach U1. Check software serial selection. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B31) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_2 to U1. SENSOR_3 to U1. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B32) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_4 to U1. SENSOR_5 to U1. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B33) | Sensor pairs | 5V to U1. GND to MOD1. SENSOR_6 to U1. SENSOR_7 to U1. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B34) | Servo pairs | GND to MOD1. SERVO_1 to U1. SERVO_2 to U1. V_GATED to F1. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B35) | Servo pairs | GND to MOD1. SERVO_3 to U1. SERVO_4/MOSI to U1. V_GATED to F1. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B36) | 5V rails | Only 5V and GND are assigned. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B37) | 5V rails | Only 5V and GND are assigned. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B38) | AVR programming | MISO, SCK and SERVO_4/MOSI reach U1. Check loading on JP9 before programming. |
| [MOD1](oomp_normalized/presentation/functional_blocks.html#B39) | XBee socket | XBEE_TXO and XBEE_RXI are radio serial. DIO3 reaches U6. Check the fitted radio and routing. |
<!-- catalogue-blocks:end -->

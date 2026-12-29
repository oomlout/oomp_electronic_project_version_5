# hardware/ludusProtoShield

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

OOMP matched **37 of 44 eligible references (84.1%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP0, JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16, JP17, JP18, JP19 | 20 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP20, JP21, JP22, JP23 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2 | 2 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4, LED5 | 3 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el`](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 10uf , 20V | EIA3528 | Component family was inferred, but package size was not. |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| F2 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| S1 | SWITCH-SPDTSMD | AYZ0202 | check pole mapping |
| S2 | SWITCH-SPDTSMD | AYZ0202 | check pole mapping |
| S4 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | ARDUINO | UNO_R3_SHIELD_NOLABELS_LOCK | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Ludus_ProtoShield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ludus_proto_shield_ludus_proto_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [motor](../../navigation/board_pattern/drive/motor/README.md) / [example_0010](../board_pattern_drive_motor/example/example_0010/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ludus Proto Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0372/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0012/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0012/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0283/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0318/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0120/README.md) |

[Activity](#circuit-1) | [Motor](#circuit-2) | [Capacitor](#circuit-3) | [Strap](#circuit-4) | [Arduino shield](#circuit-5) | [Data only header](#circuit-6) | [GPIO header](#circuit-7) | [I²C header](#circuit-8) | [Motor outputs header](#circuit-9) | [Switch](#circuit-10) | [Reset](#circuit-11) | [Overcurrent](#circuit-12) | [Test contacts](#circuit-13)

<a name="circuit-1"></a>
### Activity · 3 × BLUE · 2 × Yellow

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0564](../functional_block_indicator_activity/example/example_0564/README.md) | [LED3 BLUE](https://oom.lt/electronic_led_0603_blue) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B2 · Activity · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0565](../functional_block_indicator_activity/example/example_0565/README.md) | [LED4 BLUE](https://oom.lt/electronic_led_0603_blue) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Activity · LED5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0566](../functional_block_indicator_activity/example/example_0566/README.md) | [LED5 BLUE](https://oom.lt/electronic_led_0603_blue) · [R5 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B4 · Activity · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0567](../functional_block_indicator_activity/example/example_0567/README.md) | [LED1 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B5 · Activity · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0568](../functional_block_indicator_activity/example/example_0568/README.md) | [LED2 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Motor · U2 · TB6612FNG

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Motor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [tb6612](../../navigation/functional_block/drive/motor/tb6612/README.md) / [example_0012](../functional_block_drive_motor_tb6612/example/example_0012/README.md) | [U2 TB6612FNG](https://oom.lt/electronic_ic_driver_dual_h_bridge_ssop_24_toshiba_tb6612fng_o_c_8_el) |

<a name="circuit-3"></a>
### Capacitor · 2 × 0.1uF · 10uf , 20V

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1079](../functional_block_analog_capacitor/example/example_1079/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1080](../functional_block_analog_capacitor/example/example_1080/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1081](../functional_block_analog_capacitor/example/example_1081/README.md) | C4 10uf , 20V (unmatched) |

<a name="circuit-4"></a>
### Strap · 2 × JUMPER-PAD-3-NC_BY_TRACE

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0672](../functional_block_configuration_strap/example/example_0672/README.md) | SJ3 JUMPER-PAD-3-NC_BY_TRACE (unmatched) |
| [B11 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0673](../functional_block_configuration_strap/example/example_0673/README.md) | SJ4 JUMPER-PAD-3-NC_BY_TRACE (unmatched) |

<a name="circuit-5"></a>
### Arduino shield · U1 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Arduino shield · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0041](../functional_block_connector_arduino/example/example_0041/README.md)<br>U1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 ARDUINO (unmatched) |

<a name="circuit-6"></a>
### Data only header · 12 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Data only header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1907](../functional_block_connector_header/example/example_1907/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP14 A0](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B14 · Data only header · JP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1908](../functional_block_connector_header/example/example_1908/README.md)<br>JP15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP15 A1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B15 · Data only header · JP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1909](../functional_block_connector_header/example/example_1909/README.md)<br>JP16 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP16 A2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B16 · Data only header · JP17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1910](../functional_block_connector_header/example/example_1910/README.md)<br>JP17 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP17 A3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B17 · Data only header · JP18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1911](../functional_block_connector_header/example/example_1911/README.md)<br>JP18 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP18 A4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B18 · Data only header · JP19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1912](../functional_block_connector_header/example/example_1912/README.md)<br>JP19 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP19 A5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B26 · Data only header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1920](../functional_block_connector_header/example/example_1920/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP3 D3](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B27 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1921](../functional_block_connector_header/example/example_1921/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP4 D4](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B28 · Data only header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1922](../functional_block_connector_header/example/example_1922/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP5 D5](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B29 · Data only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1923](../functional_block_connector_header/example/example_1923/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP6 D6](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B30 · Data only header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1924](../functional_block_connector_header/example/example_1924/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP7 D7](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B31 · Data only header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1925](../functional_block_connector_header/example/example_1925/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP8 D8](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-7"></a>
### GPIO header · 8 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · GPIO header · JP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1913](../functional_block_connector_header/example/example_1913/README.md)<br>JP0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP0 D0](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B20 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1914](../functional_block_connector_header/example/example_1914/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP1 D1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B21 · GPIO header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1915](../functional_block_connector_header/example/example_1915/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP10 D10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B22 · GPIO header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1916](../functional_block_connector_header/example/example_1916/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP11 D11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B23 · GPIO header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1917](../functional_block_connector_header/example/example_1917/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP12 D12](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B24 · GPIO header · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1918](../functional_block_connector_header/example/example_1918/README.md)<br>JP13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP13 D13](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B25 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1919](../functional_block_connector_header/example/example_1919/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 D2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B32 · GPIO header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1926](../functional_block_connector_header/example/example_1926/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP9 D9](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-8"></a>
### I²C header · 2 × 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B33 · I²C header · JP22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1927](../functional_block_connector_header/example/example_1927/README.md)<br>JP22 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP22 M04LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B35 · I²C header · JP20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1929](../functional_block_connector_header/example/example_1929/README.md)<br>JP20 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP20 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-9"></a>
### Motor outputs header · 2 × 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Motor outputs header · JP23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1928](../functional_block_connector_header/example/example_1928/README.md)<br>JP23 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP23 M04LOCK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B36 · Motor outputs header · JP21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1930](../functional_block_connector_header/example/example_1930/README.md)<br>JP21 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP21 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-10"></a>
### Switch · 2 × SWITCH-SPDTSMD

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0528](../functional_block_input_switch/example/example_0528/README.md) | [S1 SWITCH-SPDTSMD](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |
| [B38 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0529](../functional_block_input_switch/example/example_0529/README.md) | [S2 SWITCH-SPDTSMD](https://oom.lt/electronic_switch_slide_surface_mount_dpdt_ck_ayz0202agrl) (candidate) |

<a name="circuit-11"></a>
### Reset · S4 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Reset · S4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0148](../functional_block_programming_reset/example/example_0148/README.md) | S4 RESET (unmatched) |

<a name="circuit-12"></a>
### Overcurrent · 2 × PTCSMD

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Overcurrent · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0039](../functional_block_protection_overcurrent/example/example_0039/README.md) | F1 PTCSMD (unmatched) |
| [B41 · Overcurrent · F2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [example_0040](../functional_block_protection_overcurrent/example/example_0040/README.md) | F2 PTCSMD (unmatched) |

<a name="circuit-13"></a>
### Test contacts · 11 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B42 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0730](../functional_block_test_contact/example/example_0730/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B43 · Test contacts · TP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0688](../functional_block_test_contact/example/example_0688/README.md) | TP10 TEST-POINT3X5 (unmatched) |
| [B44 · Test contacts · TP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0497](../functional_block_test_contact/example/example_0497/README.md) | TP11 TEST-POINT3X5 (unmatched) |
| [B45 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0731](../functional_block_test_contact/example/example_0731/README.md) | TP2 TEST-POINT3X5 (unmatched) |
| [B46 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0732](../functional_block_test_contact/example/example_0732/README.md) | TP3 TEST-POINT3X5 (unmatched) |
| [B47 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0733](../functional_block_test_contact/example/example_0733/README.md) | TP4 TEST-POINT3X5 (unmatched) |
| [B48 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0734](../functional_block_test_contact/example/example_0734/README.md) | TP5 TEST-POINT3X5 (unmatched) |
| [B49 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0735](../functional_block_test_contact/example/example_0735/README.md) | TP6 TEST-POINT3X5 (unmatched) |
| [B50 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0501](../functional_block_test_contact/example/example_0501/README.md) | TP7 TEST-POINT3X5 (unmatched) |
| [B51 · Test contacts · TP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0736](../functional_block_test_contact/example/example_0736/README.md) | TP8 TEST-POINT3X5 (unmatched) |
| [B52 · Test contacts · TP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59dd1b&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0737](../functional_block_test_contact/example/example_0737/README.md) | TP9 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

F1 and F2 separate fused rails. S1 and S2 select header power. Opposite LED branches span each motor output pair.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

52 blocks · 188 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B12) | Arduino motor controls | AIN1, AIN2, BIN1 and BIN2 set direction alongside PWMA and PWMB. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B13) | Host A0 | A0 shares this row with ground and the S1 selected supply. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B14) | Host A1 | A1 shares this row with ground and the S1 selected supply. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B15) | Host A2 | A2 shares this row with ground and the S1 selected supply. |
| [JP17](oomp_normalized/presentation/functional_blocks.html#B16) | Host A3 | A3 shares this row with ground and the S1 selected supply. |
| [JP18](oomp_normalized/presentation/functional_blocks.html#B17) | Host A4 | A4 shares this row with ground and the S1 selected supply. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B18) | Host A5 | A5 shares this row with ground and the S1 selected supply. |
| [JP0](oomp_normalized/presentation/functional_blocks.html#B19) | Host D0 | D0 shares this row with ground and the S2 selected supply. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Host D1 | D1 shares this row with ground and the S2 selected supply. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B21) | Host D10 | D10 shares this row with ground and the S2 selected supply. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B22) | Host D11 | D11 shares this row with ground and the S2 selected supply. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B23) | Host D12 | D12 shares this row with ground and the S2 selected supply. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B24) | Host D13 | D13 shares this row with ground and the S2 selected supply. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B25) | Host D2 | D2 shares this row with ground and the S2 selected supply. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B26) | Host PWMA | PWMA shares this row with ground and the S2 selected supply. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B27) | Host AIN1 | AIN1 shares this row with ground and the S2 selected supply. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B28) | Host AIN2 | AIN2 shares this row with ground and the S2 selected supply. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B29) | Host PWMB | PWMB shares this row with ground and the S2 selected supply. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B30) | Host BIN1 | BIN1 shares this row with ground and the S2 selected supply. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B31) | Host BIN2 | BIN2 shares this row with ground and the S2 selected supply. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B32) | Host D9 | D9 shares this row with ground and the S2 selected supply. |
| [JP22](oomp_normalized/presentation/functional_blocks.html#B33) | I²C access | SCL_I2C_PORT and SDA_I2C_PORT share SJ3 and SJ4 with host choices. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B34) | Motor outputs | AOUT1/2 and BOUT1/2 reach the bridge and opposing LED pairs. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B35) | I²C access | SCL_I2C_PORT and SDA_I2C_PORT share SJ3 and SJ4 with host choices. |
| [JP21](oomp_normalized/presentation/functional_blocks.html#B36) | Motor outputs | AOUT1/2 and BOUT1/2 reach the bridge and opposing LED pairs. |
<!-- catalogue-blocks:end -->

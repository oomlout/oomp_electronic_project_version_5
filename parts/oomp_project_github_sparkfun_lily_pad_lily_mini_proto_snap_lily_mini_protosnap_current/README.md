# Hardware/LilyMini_Protosnap

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_lily_mini_proto_snap_lily_mini_protosnap_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **21 of 34 eligible references (61.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 158 other references. The PCB contains 170 footprints. The last render placed 15 component models. Check model coverage for S2, D3, SEWTAPLSOUT0, D6, BAT1, SEWTAPLS-0, D1, D4, S1, SEWTAPLS+0, D5, JP1, U3, JP2, Q1, Y1, SJ1, D2, U1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_15_pico_farad`](https://oom.lt/electronic_capacitor_0603_15_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D3, D4, D5, D6 | 4 | [`electronic_led_1206_white`](https://oom.lt/electronic_led_1206_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R6 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R5 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7, R8, R9, R10 | 4 | [`electronic_resistor_0603_150_ohm`](https://oom.lt/electronic_resistor_0603_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| Y1 | 1 | [`electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf`](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | CR2032 | BATTERY_20MM_PTH_KIT | No supported OOMP component family could be inferred. |
| D1 | 0.13_RGB_LEDPLCC | P-LCC-4-3 | Component family was inferred, but package size was not. |
| D2 | RB751 | SOD-523 | Component family was inferred, but package size was not. |
| JP1 | USB_MICROB_PLUGUSB-B-MICRO-SMD-VERT | USB-B-MICRO-SMD_VERT | No supported OOMP component family could be inferred. |
| Q1 | ZXMP6A13F | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD-4.6X2.8MM | TACTILE_SWITCH_SMD_4.6X2.8MM | No supported OOMP component family could be inferred. |
| S2 | SWITCH-MOMENTARY-2SMD-REDUNDANT | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| SEWTAPLS+0 | PLUS | PETAL-SMALL-2SIDE | No supported OOMP component family could be inferred. |
| SEWTAPLS-0 | MINUS | PETAL-SMALL-2SIDE | No supported OOMP component family could be inferred. |
| SEWTAPLSOUT0 | OUT | PETAL-SMALL-2SIDE | No supported OOMP component family could be inferred. |
| SJ1 | JUMPER-PAD-2-NO | PAD-JUMPER-2-NO_NO_SILK | No supported OOMP component family could be inferred. |
| U1 | SAMD11D14A-M | QFN-24_ALT2 | No supported OOMP component family could be inferred. |
| U3 | ALS-PT19 | ALS-PT19 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_LilyMini_ProtoSnap)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_lily_mini_proto_snap_lily_mini_protosnap_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [example_0018](../board_pattern_mcu_breakout/example/example_0018/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Lily Mini Protosnap modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SWD](../interface_programming_swd/example/example_0133/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0723/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0803/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0789/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0696/README.md) |

[Sew tabs](#circuit-1) | [Activity](#circuit-2) | [Microcontroller](#circuit-3) | [Linear regulator](#circuit-4) | [Optical sensor](#circuit-5) | [Capacitor](#circuit-6) | [Diode](#circuit-7) | [Rail bias](#circuit-8) | [Resistor](#circuit-9) | [Transistor](#circuit-10) | [Coin cell](#circuit-11) | [Crystal](#circuit-12) | [Load capacitor](#circuit-13) | [Strap](#circuit-14) | [Contact](#circuit-15) | [Power header](#circuit-16) | [USB](#circuit-17) | [Rgb led](#circuit-18) | [Switch](#circuit-19)

<a name="circuit-1"></a>
### Sew tabs · SEWTAPLS-0 · MINUS

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs · SEWTAPLS-0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0051](../functional_block_connector_sew_tab/example/example_0051/README.md) | SEWTAPLS-0 MINUS (unmatched) · SEWTAPLSOUT0 OUT (unmatched) · SEWTAPLS+0 PLUS (unmatched) · JP20 SEWTAP6 (unmatched) · JP21 SEWTAP6 (unmatched) · JP22 SEWTAP6 (unmatched) · JP23 SEWTAP6 (unmatched) · JP24 SEWTAP6 (unmatched) · JP25 SEWTAP6 (unmatched) · JP26 SEWTAP6 (unmatched) · JP27 SEWTAP6 (unmatched) · JP12 SEWTAP8 (unmatched) · JP13 SEWTAP8 (unmatched) · SEWTAP+0 SEWTAP8 (unmatched) · SEWTAP-0 SEWTAP8 (unmatched) · SEWTAP1 SEWTAP8 (unmatched) · SEWTAP2 SEWTAP8 (unmatched) · SEWTAP3 SEWTAP8 (unmatched) · SEWTAP4 SEWTAP8 (unmatched) |

<a name="circuit-2"></a>
### Activity · 4 × LED-WHITE1206

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0900](../functional_block_indicator_activity/example/example_0900/README.md) | [D3 LED-WHITE1206](https://oom.lt/electronic_led_1206_white) · [R7 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B3 · Activity · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0901](../functional_block_indicator_activity/example/example_0901/README.md) | [D4 LED-WHITE1206](https://oom.lt/electronic_led_1206_white) · [R8 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B4 · Activity · D5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0902](../functional_block_indicator_activity/example/example_0902/README.md) | [D5 LED-WHITE1206](https://oom.lt/electronic_led_1206_white) · [R9 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B5 · Activity · D6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0903](../functional_block_indicator_activity/example/example_0903/README.md) | [D6 LED-WHITE1206](https://oom.lt/electronic_led_1206_white) · [R10 150](https://oom.lt/electronic_resistor_0603_150_ohm) |

<a name="circuit-3"></a>
### Microcontroller · U1 · SAMD11D14A-M

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Microcontroller · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [samd11](../../navigation/functional_block/controller/microcontroller/samd11/README.md) / [example_0001](../functional_block_controller_microcontroller_samd11/example/example_0001/README.md)<br>↳ Local bypass · C4 0.1uF · VDD to GND | U1 SAMD11D14A-M (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Linear regulator · U2 · AP2112K-3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0142](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0142/README.md) | [U2 AP2112K-3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) |

<a name="circuit-5"></a>
### Optical sensor · U3 · ALS-PT19

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Optical sensor · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [alspt19](../../navigation/functional_block/sensor/optical/alspt19/README.md) / [example_0003](../functional_block_sensor_optical_alspt19/example/example_0003/README.md) | U3 ALS-PT19 (unmatched) |

<a name="circuit-6"></a>
### Capacitor · C3 · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1677](../functional_block_analog_capacitor/example/example_1677/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Diode · D2 · RB751

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0582](../functional_block_analog_diode/example/example_0582/README.md) | D2 RB751 (unmatched) |

<a name="circuit-8"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1957](../functional_block_analog_rail_bias/example/example_1957/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1958](../functional_block_analog_rail_bias/example/example_1958/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-9"></a>
### Resistor · 2 × 330 · 1K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1260](../functional_block_analog_resistor/example/example_1260/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1261](../functional_block_analog_resistor/example/example_1261/README.md) | [R3 2K](https://oom.lt/electronic_resistor_0603_2000_ohm) |
| [B15 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1262](../functional_block_analog_resistor/example/example_1262/README.md) | [R2 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B16 · Resistor · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1263](../functional_block_analog_resistor/example/example_1263/README.md) | [R5 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-10"></a>
### Transistor · Q1 · ZXMP6A13F

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0332](../functional_block_analog_transistor/example/example_0332/README.md) | Q1 ZXMP6A13F (unmatched) |

<a name="circuit-11"></a>
### Coin cell · BAT1 · CR2032

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Coin cell · BAT1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [example_0038](../functional_block_battery_coin_cell/example/example_0038/README.md) | BAT1 CR2032 (unmatched) |

<a name="circuit-12"></a>
### Crystal · Y1 · 32.768kHz

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Crystal · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0184](../functional_block_clock_crystal/example/example_0184/README.md) | [Y1 32.768kHz](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) |

<a name="circuit-13"></a>
### Load capacitor · 2 × 15pF

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Load capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [example_0025](../functional_block_clock_load_capacitor/example/example_0025/README.md) | [C1 15pF](https://oom.lt/electronic_capacitor_0603_15_pico_farad) |
| [B21 · Load capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [example_0026](../functional_block_clock_load_capacitor/example/example_0026/README.md) | [C2 15pF](https://oom.lt/electronic_capacitor_0603_15_pico_farad) |

<a name="circuit-14"></a>
### Strap · SJ1 · JUMPER-PAD-2-NO

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1015](../functional_block_configuration_strap/example/example_1015/README.md) | SJ1 JUMPER-PAD-2-NO (unmatched) |

<a name="circuit-15"></a>
### Contact · 6 × M01_POGOPAD_20M_NS_1S_ROUND · M01_POGOPAD_20M_NS_1S_SQUARE

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Contact · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0427](../functional_block_connector_contact/example/example_0427/README.md) | JP4 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B24 · Contact · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0428](../functional_block_connector_contact/example/example_0428/README.md) | JP5 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B25 · Contact · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0429](../functional_block_connector_contact/example/example_0429/README.md) | JP6 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B26 · Contact · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0430](../functional_block_connector_contact/example/example_0430/README.md) | JP7 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B27 · Contact · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0431](../functional_block_connector_contact/example/example_0431/README.md) | JP8 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B28 · Contact · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0432](../functional_block_connector_contact/example/example_0432/README.md) | JP9 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B29 · Contact · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0433](../functional_block_connector_contact/example/example_0433/README.md) | JP3 M01_POGOPAD_20M_NS_1S_SQUARE (unmatched) |

<a name="circuit-16"></a>
### Power header · JP2 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Power header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2791](../functional_block_connector_header/example/example_2791/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [JP2 M01SMDNS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-17"></a>
### USB · JP1 · USB_MICROB_PLUGUSB-B-MICRO-SMD-VERT

| Circuit and taxonomy | Components |
|---|---|
| [B31 · USB · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0366](../functional_block_connector_usb/example/example_0366/README.md) | JP1 USB_MICROB_PLUGUSB-B-MICRO-SMD-VERT (unmatched) |

<a name="circuit-18"></a>
### Rgb led · D1 · 0.13_RGB_LEDPLCC

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Rgb led · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [example_0010](../functional_block_indicator_rgb_led/example/example_0010/README.md) | D1 0.13_RGB_LEDPLCC (unmatched) |

<a name="circuit-19"></a>
### Switch · SWITCH-MOMENTARY-2SMD-4.6X2.8MM · SWITCH-MOMENTARY-2SMD-REDUNDANT

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0694](../functional_block_input_switch/example/example_0694/README.md) | S1 SWITCH-MOMENTARY-2SMD-4.6X2.8MM (unmatched) |
| [B34 · Switch · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0695](../functional_block_input_switch/example/example_0695/README.md) | S2 SWITCH-MOMENTARY-2SMD-REDUNDANT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 126 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->

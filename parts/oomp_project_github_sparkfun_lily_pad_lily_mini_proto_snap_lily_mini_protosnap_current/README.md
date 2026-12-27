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

OOMP matched **21 of 34 eligible references (61.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 158 other references. The PCB contains 170 footprints. The last render placed 15 component models.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lily Mini Protosnap modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Battery](#battery-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Input](#input-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_dc39eb_b1](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_dc39eb_b1/README.md) | SEWTAPLS-0 MINUS (unmatched) · SEWTAPLSOUT0 OUT (unmatched) · SEWTAPLS+0 PLUS (unmatched) · JP20 SEWTAP6 (unmatched) · JP21 SEWTAP6 (unmatched) · JP22 SEWTAP6 (unmatched) · JP23 SEWTAP6 (unmatched) · JP24 SEWTAP6 (unmatched) · JP25 SEWTAP6 (unmatched) · JP26 SEWTAP6 (unmatched) · JP27 SEWTAP6 (unmatched) · JP12 SEWTAP8 (unmatched) · JP13 SEWTAP8 (unmatched) · SEWTAP+0 SEWTAP8 (unmatched) · SEWTAP-0 SEWTAP8 (unmatched) · SEWTAP1 SEWTAP8 (unmatched) · SEWTAP2 SEWTAP8 (unmatched) · SEWTAP3 SEWTAP8 (unmatched) · SEWTAP4 SEWTAP8 (unmatched) |
| [B23 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_dc39eb_b23](../../navigation/functional_block/connector/contact/sparkfun/spar_dc39eb_b23/README.md) | JP4 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B24 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_dc39eb_b24_revision_2](../../navigation/functional_block/connector/contact/sparkfun/spar_dc39eb_b24_revision_2/README.md) | JP5 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B25 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_dc39eb_b25_revision_2](../../navigation/functional_block/connector/contact/sparkfun/spar_dc39eb_b25_revision_2/README.md) | JP6 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B26 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_dc39eb_b26_revision_2](../../navigation/functional_block/connector/contact/sparkfun/spar_dc39eb_b26_revision_2/README.md) | JP7 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B27 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_dc39eb_b27_revision_2](../../navigation/functional_block/connector/contact/sparkfun/spar_dc39eb_b27_revision_2/README.md) | JP8 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B28 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_dc39eb_b28_revision_2](../../navigation/functional_block/connector/contact/sparkfun/spar_dc39eb_b28_revision_2/README.md) | JP9 M01_POGOPAD_20M_NS_1S_ROUND (unmatched) |
| [B29 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [sparkfun](../../navigation/functional_block/connector/contact/sparkfun/README.md) / [spar_dc39eb_b29_revision_2](../../navigation/functional_block/connector/contact/sparkfun/spar_dc39eb_b29_revision_2/README.md) | JP3 M01_POGOPAD_20M_NS_1S_SQUARE (unmatched) |
| [B30 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_dc39eb_b30](../../navigation/functional_block/connector/header/sparkfun/spar_dc39eb_b30/README.md) | [JP2 M01SMDNS](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B31 · Usb](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [sparkfun](../../navigation/functional_block/connector/usb/sparkfun/README.md) / [spar_dc39eb_b31](../../navigation/functional_block/connector/usb/sparkfun/spar_dc39eb_b31/README.md) | JP1 USB_MICROB_PLUGUSB-B-MICRO-SMD-VERT (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_dc39eb_b2](../../navigation/functional_block/indicator/activity/sparkfun/spar_dc39eb_b2/README.md) | [D3 LED-WHITE1206](https://oom.lt/electronic_led_1206_white) · [R7 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_dc39eb_b3_revision_2](../../navigation/functional_block/indicator/activity/sparkfun/spar_dc39eb_b3_revision_2/README.md) | [D4 LED-WHITE1206](https://oom.lt/electronic_led_1206_white) · [R8 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_dc39eb_b4_revision_2](../../navigation/functional_block/indicator/activity/sparkfun/spar_dc39eb_b4_revision_2/README.md) | [D5 LED-WHITE1206](https://oom.lt/electronic_led_1206_white) · [R9 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_dc39eb_b5_revision_2](../../navigation/functional_block/indicator/activity/sparkfun/spar_dc39eb_b5_revision_2/README.md) | [D6 LED-WHITE1206](https://oom.lt/electronic_led_1206_white) · [R10 150](https://oom.lt/electronic_resistor_0603_150_ohm) |
| [B32 · Rgb led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb_led](../../navigation/functional_block/indicator/rgb_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/rgb_led/sparkfun/README.md) / [spar_dc39eb_b32](../../navigation/functional_block/indicator/rgb_led/sparkfun/spar_dc39eb_b32/README.md) | D1 0.13_RGB_LEDPLCC (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · SAMD11D14A-M](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [samd11](../../navigation/functional_block/controller/microcontroller/samd11/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/samd11/sparkfun/README.md) / [spar_dc39eb_b6](../../navigation/functional_block/controller/microcontroller/samd11/sparkfun/spar_dc39eb_b6/README.md) | U1 SAMD11D14A-M (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · AP2112K-3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_dc39eb_b7](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_dc39eb_b7/README.md) | [U2 AP2112K-3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · ALS-PT19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [alspt19](../../navigation/functional_block/sensor/optical/alspt19/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/alspt19/sparkfun/README.md) / [spar_dc39eb_b8](../../navigation/functional_block/sensor/optical/alspt19/sparkfun/spar_dc39eb_b8/README.md) | U3 ALS-PT19 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_dc39eb_b9](../../navigation/functional_block/analog/capacitor/sparkfun/spar_dc39eb_b9/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · Diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [sparkfun](../../navigation/functional_block/analog/diode/sparkfun/README.md) / [spar_dc39eb_b10](../../navigation/functional_block/analog/diode/sparkfun/spar_dc39eb_b10/README.md) | [D2 RB751](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_dc39eb_b11](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_dc39eb_b11/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_dc39eb_b12_revision_2](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_dc39eb_b12_revision_2/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_dc39eb_b13](../../navigation/functional_block/analog/resistor/sparkfun/spar_dc39eb_b13/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_dc39eb_b14_revision_2](../../navigation/functional_block/analog/resistor/sparkfun/spar_dc39eb_b14_revision_2/README.md) | [R3 2K](https://oom.lt/electronic_resistor_0603_2000_ohm) |
| [B15 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_dc39eb_b15_revision_2](../../navigation/functional_block/analog/resistor/sparkfun/spar_dc39eb_b15_revision_2/README.md) | [R2 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B16 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_dc39eb_b16_revision_2](../../navigation/functional_block/analog/resistor/sparkfun/spar_dc39eb_b16_revision_2/README.md) | [R5 330](https://oom.lt/electronic_resistor_0603_330_ohm) |
| [B17 · Transistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [sparkfun](../../navigation/functional_block/analog/transistor/sparkfun/README.md) / [spar_dc39eb_b17](../../navigation/functional_block/analog/transistor/sparkfun/spar_dc39eb_b17/README.md) | Q1 ZXMP6A13F (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_dc39eb_b18](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_dc39eb_b18/README.md) | BAT1 CR2032 (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_dc39eb_b19](../../navigation/functional_block/clock/crystal/sparkfun/spar_dc39eb_b19/README.md) | [Y1 32.768kHz](https://oom.lt/electronic_crystal_3215_surface_mount_2_pin_32_768_khz_12_5_pf) |
| [B20 · Load capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [sparkfun](../../navigation/functional_block/clock/load_capacitor/sparkfun/README.md) / [spar_dc39eb_b20](../../navigation/functional_block/clock/load_capacitor/sparkfun/spar_dc39eb_b20/README.md) | [C1 15pF](https://oom.lt/electronic_capacitor_0603_15_pico_farad) |
| [B21 · Load capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [load_capacitor](../../navigation/functional_block/clock/load_capacitor/README.md) / [sparkfun](../../navigation/functional_block/clock/load_capacitor/sparkfun/README.md) / [spar_dc39eb_b21_revision_2](../../navigation/functional_block/clock/load_capacitor/sparkfun/spar_dc39eb_b21_revision_2/README.md) | [C2 15pF](https://oom.lt/electronic_capacitor_0603_15_pico_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_dc39eb_b22](../../navigation/functional_block/configuration/strap/sparkfun/spar_dc39eb_b22/README.md) | SJ1 JUMPER-PAD-2-NO (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B33 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_dc39eb_b33](../../navigation/functional_block/input/switch/sparkfun/spar_dc39eb_b33/README.md) | S1 SWITCH-MOMENTARY-2SMD-4.6X2.8MM (unmatched) |
| [B34 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc39eb&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_dc39eb_b34_revision_2](../../navigation/functional_block/input/switch/sparkfun/spar_dc39eb_b34_revision_2/README.md) | S2 SWITCH-MOMENTARY-2SMD-REDUNDANT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 126 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->

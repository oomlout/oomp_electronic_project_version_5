# Adafruit EZ-Link Shield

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

OOMP matched **20 of 29 eligible references (69.0%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0805_red`](https://oom.lt/electronic_led_0805_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3, LED4 | 2 | [`electronic_led_0805_blue`](https://oom.lt/electronic_led_0805_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R6 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0805_47_ohm`](https://oom.lt/electronic_resistor_0805_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R10 | 2 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | 74LVC2G34DBVR | SOT23-6 | No supported OOMP component family could be inferred. |
| IC2 | 741G07DBVAHC | SOT23-5 | No supported OOMP component family could be inferred. |
| JP5 | HEADER-2X3 | 2X03_ROUND_70MIL | Component family was inferred, but package size was not. |
| SW1 | SPST_TACT-KMR2 | KMR2 | No supported OOMP component family could be inferred. |
| SW2 | DPDT-EG1390 | EG1390 | No supported OOMP component family could be inferred. |
| SW3 | SPST_TACT-EVQQ2 | EVQ-Q2 | No supported OOMP component family could be inferred. |
| U1 | BlueFruit | BLUETOOTH_MODULE | No supported OOMP component family could be inferred. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U$5 | ARDUINO_R3_ICSP | ARDUINOR3_ICSP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-Bluefruit-EZ-Link-Shield-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bluefruit_ez_link_shield_pcb_adafruit_ez_link_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio_shield](../../navigation/board_pattern/radio_shield/README.md) / [uart](../../navigation/board_pattern/radio_shield/uart/README.md) / [adafruit](../../navigation/board_pattern/radio_shield/uart/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit EZ Link Shield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Logic](#logic-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/indicator/activity/adafruit/adaf_595a03/README.md) | [LED3 Blue](https://oom.lt/electronic_led_0805_blue) · [R8 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_595a03_b2](../../navigation/functional_block/indicator/activity/adafruit/adaf_595a03_b2/README.md) | [LED4 Blue](https://oom.lt/electronic_led_0805_blue) · [R10 220](https://oom.lt/electronic_resistor_0805_220_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_595a03_b3](../../navigation/functional_block/indicator/activity/adafruit/adaf_595a03_b3/README.md) | [LED1 RED](https://oom.lt/electronic_led_0805_red) · [R2 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_595a03/README.md) | U2 MIC5225-3.3 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B25 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [adafruit](../../navigation/functional_block/analog/capacitor/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/analog/capacitor/adafruit/adaf_595a03/README.md) | [C2 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_595a03/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_595a03_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_595a03_b7/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_d68dc2/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B9 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/analog/resistor/adafruit/adaf_d68dc2/README.md) | [R5 2.2K](https://oom.lt/electronic_resistor_0805_2200_ohm) |
| [B10 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [adafruit](../../navigation/functional_block/analog/resistor/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/analog/resistor/adafruit/adaf_595a03/README.md) | [R7 47 ohm](https://oom.lt/electronic_resistor_0805_47_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Bluetooth](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [bluetooth](../../navigation/functional_block/communication/radio/bluetooth/README.md) / [adafruit](../../navigation/functional_block/communication/radio/bluetooth/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/communication/radio/bluetooth/adafruit/adaf_595a03/README.md) | U1 BlueFruit (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/configuration/strap/adafruit/adaf_595a03/README.md) | SJ1 SOLDERJUMPER_2WAY (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/connector/arduino/adafruit/adaf_595a03/README.md) | U$5 ARDUINO_R3_ICSP (unmatched) |
| [B14 · Serial and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/connector/header/adafruit/adaf_595a03/README.md) | [JP1 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B15 · SPI and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_595a03_b15](../../navigation/functional_block/connector/header/adafruit/adaf_595a03_b15/README.md) | JP5 HEADER-2X3 (unmatched) |
| [B16 · Arduino bus row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_595a03_b16](../../navigation/functional_block/connector/header/adafruit/adaf_595a03_b16/README.md) | [U$6 PINHD-1X10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B17 · Host breakout](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_595a03_b17](../../navigation/functional_block/connector/header/adafruit/adaf_595a03_b17/README.md) | [JP6 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B18 · Serial routing](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_595a03_b18](../../navigation/functional_block/connector/header/adafruit/adaf_595a03_b18/README.md) | [JP3 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B19 · Power and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_595a03_b19](../../navigation/functional_block/connector/header/adafruit/adaf_595a03_b19/README.md) | [JP4 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/input/switch/adafruit/adaf_595a03/README.md) | SW2 DPDT-EG1390 (unmatched) |
| [B21 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_595a03_b21](../../navigation/functional_block/input/switch/adafruit/adaf_595a03_b21/README.md) | SW3 SPST_TACT-EVQQ2 (unmatched) |
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/input/switch/adafruit/adaf_d68dc2/README.md) | SW1 SPST_TACT-KMR2 (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · 74lvc2g34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc2g34](../../navigation/functional_block/level_translation/integrated/74lvc2g34/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc2g34/adafruit/README.md) / [adaf_d68dc2](../../navigation/functional_block/level_translation/integrated/74lvc2g34/adafruit/adaf_d68dc2/README.md) | IC1 74LVC2G34DBVR (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [buffer](../../navigation/functional_block/logic/buffer/README.md) / [adafruit](../../navigation/functional_block/logic/buffer/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/logic/buffer/adafruit/adaf_595a03/README.md) | IC2 74AHC1G07DBV (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=595a03&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [adafruit](../../navigation/functional_block/programming/reset_bias/adafruit/README.md) / [adaf_595a03](../../navigation/functional_block/programming/reset_bias/adafruit/adaf_595a03/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SW2 selects serial routing. SJ1 selects RTS or DTR for the reset coupling. PAIR_2 reaches the radio through R5. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

26 blocks · 177 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$5](oomp_normalized/presentation/functional_blocks.html#B13) | Arduino radio serial | D0, D1 and reset reach the shield alongside 5 V, ground and the serial routing options. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | Serial and status | SRX and STX reach SW2 alongside DSR_5V and STATE. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | SPI and control | SPI_CLK, CS and both data signals reach the radio. |
| [U$6](oomp_normalized/presentation/functional_blocks.html#B16) | Arduino bus row | Host SCL/SDA, D8–13, AREF and ground pass through. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B17) | Host breakout | A0–5 reach the host. Check the shared pin labels before bus use. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B18) | Serial routing | D0 and D1 reach SW2 alongside host digital pins. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Power and control | Host supply and reset contacts. |
<!-- catalogue-blocks:end -->

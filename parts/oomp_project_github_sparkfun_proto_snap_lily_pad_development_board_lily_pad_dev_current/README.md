# Hardware/LilyPad-Dev-v34

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_snap_lily_pad_development_board_lily_pad_dev_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 78 eligible references (34.6%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 183 other references. The PCB contains 232 footprints. The last render placed 22 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9, C10 | 2 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED0, LED1, LED2, LED3, LED4 | 5 | [`electronic_led_1206_white`](https://oom.lt/electronic_led_1206_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R0, R8, R9, R10, R11 | 5 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R12 | 2 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R7, R13 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0402_200_ohm`](https://oom.lt/electronic_resistor_0402_200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4, R5 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6 | 1 | [`electronic_resistor_0402_33_ohm`](https://oom.lt/electronic_resistor_0402_33_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | Buzzer | BUZZER-CCV | No supported OOMP component family could be inferred. |
| BUTTON-0 | SEWTAP8 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| BUTTONS0 | SEWTAP8 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| C2 | 47uF | EIA3528 | Component family was inferred, but package size was not. |
| D2 | LED-TRICOLOR | LED-TRICOLOR-SMD | Component family was inferred, but package size was not. |
| D3 | DIODESOD | SOD-323 | Component family was inferred, but package size was not. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP2 | ARDUINO_SERIAL_PROGRAMSMD | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| LED-0 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LED-1 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LED-2 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LED-3 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LED-4 | SEWTAP6 | PETAL-SMALL-2SIDE | Component family was inferred, but package size was not. |
| LIGHT2 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| LIGHT+0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| LIGHT-0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| LIGHTS0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| M1 | MOTORSMD | VIBE-MOTOR-10MM-SMD | No supported OOMP component family could be inferred. |
| S1 | On/Off | AYZ0202 | No supported OOMP component family could be inferred. |
| S2 | AYZ0202 | AYZ0202 | No supported OOMP component family could be inferred. |
| S3 | TAC_SWITCHSMD | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| S4 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| SLIDEOFF0 | SEWTAP8 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| SLIDEON0 | SEWTAP8 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| TEMP2 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| TEMP+0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| TEMP-0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| TEMPS0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MCP9700 | SOT23-3 | No supported OOMP component family could be inferred. |
| U3 | TEMT6000 | TEMT6000-SEN | No supported OOMP component family could be inferred. |
| U4 | MCP73831 | SOT23-5 | No supported OOMP component family could be inferred. |
| U$2 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$3 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$5 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$6 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$7 | MOUSE-BITE-66 | MOUSE-BITE-6 | No supported OOMP component family could be inferred. |
| U$8 | MOUSE-BITE-66 | MOUSE-BITE-6 | No supported OOMP component family could be inferred. |
| U$20 | MOUSE-BITE-4 | MOUSE-BITE-4 | No supported OOMP component family could be inferred. |
| U$24 | SEWTAP6 | PETAL-SMALL-2SIDE | No supported OOMP component family could be inferred. |
| U$32 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$32-0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| U$33 | MOUSE-BITE-3 | MOUSE-BITE-3 | No supported OOMP component family could be inferred. |
| U$33+0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| U$47 | MOUSE-BITE-2 | MOUSE-BITE-2 | No supported OOMP component family could be inferred. |
| U$51 | MOUSE-BITE-66 | MOUSE-BITE-6 | No supported OOMP component family could be inferred. |
| UNK3 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| VIBE2 | SEWTAP-NOHOLE2 | PETAL-NOHOLE-2SIDE | No supported OOMP component family could be inferred. |
| VIBE+0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| VIBE-0 | SEWTAP6 | PETAL-SMALL | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ProtoSnap-LilyPad_Development_Board)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_proto_snap_lily_pad_development_board_lily_pad_dev_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [wearable](../../navigation/board_pattern/controller/wearable/README.md) / [sparkfun](../../navigation/board_pattern/controller/wearable/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lily Pad Dev modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Sensor](#sensor-blocks) | [Indicator](#indicator-blocks) | [Battery](#battery-blocks) | [Connector](#connector-blocks) | [Controller](#controller-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Clock](#clock-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Vibration motor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [example_0001](../functional_block_drive_motor/example/example_0001/README.md) | M1 MOTORSMD (unmatched) · [D3 DIODESOD](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [R6 33](https://oom.lt/electronic_resistor_0402_33_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Light sensing](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [light](../../navigation/functional_block/sensor/light/README.md) / [example_0010](../functional_block_sensor_light/example/example_0010/README.md) | U3 TEMT6000 (unmatched) · [R7 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |
| [B14 · MCP9700](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [temperature](../../navigation/functional_block/sensor/temperature/README.md) / [mcp9700](../../navigation/functional_block/sensor/temperature/mcp9700/README.md) / [example_0002](../functional_block_sensor_temperature_mcp9700/example/example_0002/README.md) | U2 MCP9700 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · RGB branches](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [rgb](../../navigation/functional_block/indicator/rgb/README.md) / [example_0005](../functional_block_indicator_rgb/example/example_0005/README.md) | D2 LED-TRICOLOR (unmatched) · [R3 200](https://oom.lt/electronic_resistor_0402_200_ohm) · [R4 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [R5 100](https://oom.lt/electronic_resistor_0402_100_ohm) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0871](../functional_block_indicator_activity/example/example_0871/README.md) | [D1 Status](https://oom.lt/electronic_led_0603) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0875](../functional_block_indicator_activity/example/example_0875/README.md) | [LED0 White](https://oom.lt/electronic_led_1206_white) · [R0 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0876](../functional_block_indicator_activity/example/example_0876/README.md) | [LED1 White](https://oom.lt/electronic_led_1206_white) · [R8 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B9 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0877](../functional_block_indicator_activity/example/example_0877/README.md) | [LED2 White](https://oom.lt/electronic_led_1206_white) · [R9 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B10 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0872](../functional_block_indicator_activity/example/example_0872/README.md) | [LED3 White](https://oom.lt/electronic_led_1206_white) · [R10 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B11 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0873](../functional_block_indicator_activity/example/example_0873/README.md) | [LED4 White](https://oom.lt/electronic_led_1206_white) · [R11 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B12 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0874](../functional_block_indicator_activity/example/example_0874/README.md) | [D4 Yellow](https://oom.lt/electronic_led_0603_yellow) · [R12 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Charge control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [charger](../../navigation/functional_block/battery/charger/README.md) / [example_0059](../functional_block_battery_charger/example/example_0059/README.md) | U4 MCP73831 (unmatched) · [R13 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [example_0050](../functional_block_connector_sew_tab/example/example_0050/README.md) | LED+0 SEWTAP6 (unmatched) · LED+1 SEWTAP6 (unmatched) · LED+2 SEWTAP6 (unmatched) · LED+3 SEWTAP6 (unmatched) · LED+4 SEWTAP6 (unmatched) · LED-0 SEWTAP6 (unmatched) · LED-1 SEWTAP6 (unmatched) · LED-2 SEWTAP6 (unmatched) · LED-3 SEWTAP6 (unmatched) · LED-4 SEWTAP6 (unmatched) · LIGHT+0 SEWTAP6 (unmatched) · LIGHT-0 SEWTAP6 (unmatched) · LIGHTS0 SEWTAP6 (unmatched) · TEMP+0 SEWTAP6 (unmatched) · TEMP-0 SEWTAP6 (unmatched) · TEMPS0 SEWTAP6 (unmatched) · U$22 SEWTAP6 (unmatched) · U$23 SEWTAP6 (unmatched) · U$24 SEWTAP6 (unmatched) · U$25 SEWTAP6 (unmatched) · U$32-0 SEWTAP6 (unmatched) · U$33+0 SEWTAP6 (unmatched) · VIBE+0 SEWTAP6 (unmatched) · VIBE-0 SEWTAP6 (unmatched) · BUTTON-0 SEWTAP8 (unmatched) · BUTTONS0 SEWTAP8 (unmatched) · SLIDEOFF0 SEWTAP8 (unmatched) · SLIDEON0 SEWTAP8 (unmatched) · A2/16 SEWTAP9 (unmatched) · A3/17 SEWTAP9 (unmatched) · A4/18 SEWTAP9 (unmatched) · A5/19 SEWTAP9 (unmatched) · U$1 SEWTAP9 (unmatched) · U$37 SEWTAP9 (unmatched) · U$39 SEWTAP9 (unmatched) · U$4 SEWTAP9 (unmatched) · U$41 SEWTAP9 (unmatched) · U$43 SEWTAP9 (unmatched) · U$45 SEWTAP9 (unmatched) |
| [B22 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0076](../functional_block_connector_battery/example/example_0076/README.md) | JP1 LiPo (unmatched) |
| [B23 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0001](../functional_block_connector_breakaway/example/example_0001/README.md) | U$10 MOUSE-BITE-12_HOLES (unmatched) |
| [B24 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0002](../functional_block_connector_breakaway/example/example_0002/README.md) | U$11 MOUSE-BITE-12_HOLES (unmatched) |
| [B25 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0003](../functional_block_connector_breakaway/example/example_0003/README.md) | U$12 MOUSE-BITE-12_HOLES (unmatched) |
| [B26 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0004](../functional_block_connector_breakaway/example/example_0004/README.md) | U$13 MOUSE-BITE-12_HOLES (unmatched) |
| [B27 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0005](../functional_block_connector_breakaway/example/example_0005/README.md) | U$14 MOUSE-BITE-12_HOLES (unmatched) |
| [B28 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0006](../functional_block_connector_breakaway/example/example_0006/README.md) | U$15 MOUSE-BITE-12_HOLES (unmatched) |
| [B29 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0007](../functional_block_connector_breakaway/example/example_0007/README.md) | U$16 MOUSE-BITE-12_HOLES (unmatched) |
| [B30 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0008](../functional_block_connector_breakaway/example/example_0008/README.md) | U$17 MOUSE-BITE-12_HOLES (unmatched) |
| [B31 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0009](../functional_block_connector_breakaway/example/example_0009/README.md) | U$18 MOUSE-BITE-12_HOLES (unmatched) |
| [B32 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0010](../functional_block_connector_breakaway/example/example_0010/README.md) | U$19 MOUSE-BITE-12_HOLES (unmatched) |
| [B33 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0011](../functional_block_connector_breakaway/example/example_0011/README.md) | U$40 MOUSE-BITE-12_HOLES (unmatched) |
| [B34 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0012](../functional_block_connector_breakaway/example/example_0012/README.md) | U$42 MOUSE-BITE-12_HOLES (unmatched) |
| [B35 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0013](../functional_block_connector_breakaway/example/example_0013/README.md) | U$44 MOUSE-BITE-12_HOLES (unmatched) |
| [B36 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0014](../functional_block_connector_breakaway/example/example_0014/README.md) | U$46 MOUSE-BITE-12_HOLES (unmatched) |
| [B37 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0015](../functional_block_connector_breakaway/example/example_0015/README.md) | U$2 MOUSE-BITE-2 (unmatched) |
| [B38 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0016](../functional_block_connector_breakaway/example/example_0016/README.md) | U$3 MOUSE-BITE-2 (unmatched) |
| [B39 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0017](../functional_block_connector_breakaway/example/example_0017/README.md) | U$32 MOUSE-BITE-2 (unmatched) |
| [B40 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0018](../functional_block_connector_breakaway/example/example_0018/README.md) | U$47 MOUSE-BITE-2 (unmatched) |
| [B41 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0019](../functional_block_connector_breakaway/example/example_0019/README.md) | U$5 MOUSE-BITE-2 (unmatched) |
| [B42 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B42)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0020](../functional_block_connector_breakaway/example/example_0020/README.md) | U$6 MOUSE-BITE-2 (unmatched) |
| [B43 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B43)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0021](../functional_block_connector_breakaway/example/example_0021/README.md) | U$33 MOUSE-BITE-3 (unmatched) |
| [B44 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B44)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0022](../functional_block_connector_breakaway/example/example_0022/README.md) | U$20 MOUSE-BITE-4 (unmatched) |
| [B45 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B45)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0023](../functional_block_connector_breakaway/example/example_0023/README.md) | U$51 MOUSE-BITE-66 (unmatched) |
| [B46 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B46)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0024](../functional_block_connector_breakaway/example/example_0024/README.md) | U$7 MOUSE-BITE-66 (unmatched) |
| [B47 · Breakaway](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B47)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [breakaway](../../navigation/functional_block/connector/breakaway/README.md) / [example_0025](../functional_block_connector_breakaway/example/example_0025/README.md) | U$8 MOUSE-BITE-66 (unmatched) |
| [B48 · Serial programming](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B48)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2717](../functional_block_connector_header/example/example_2717/README.md) | JP2 ARDUINO_SERIAL_PROGRAMSMD (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · ATMEGA328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [example_0039](../functional_block_controller_microcontroller_atmega328/example/example_0039/README.md) | U1 ATMEGA328 (unmatched) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1619](../functional_block_analog_capacitor/example/example_1619/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1620](../functional_block_analog_capacitor/example/example_1620/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B17 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1621](../functional_block_analog_capacitor/example/example_1621/README.md) | [C10 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B18 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1622](../functional_block_analog_capacitor/example/example_1622/README.md) | [C9 4.7uF](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) |
| [B19 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1900](../functional_block_analog_rail_bias/example/example_1900/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [example_0022](../functional_block_audio_buzzer/example/example_0022/README.md) | B1 Buzzer (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [example_0038](../functional_block_clock_resonator/example/example_0038/README.md) | Y1 8MHz (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B49 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B49)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0688](../functional_block_input_switch/example/example_0688/README.md) | S2 AYZ0202 (unmatched) |
| [B50 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B50)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0689](../functional_block_input_switch/example/example_0689/README.md) | S1 On/Off (unmatched) |
| [B51 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B51)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0690](../functional_block_input_switch/example/example_0690/README.md) | S3 TAC_SWITCHSMD (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B52 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B52)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1357](../functional_block_power_supply_bypass/example/example_1357/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B53 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B53)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1358](../functional_block_power_supply_bypass/example/example_1358/README.md) | C2 47uF (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B54 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B54)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0205](../functional_block_programming_reset/example/example_0205/README.md) | S4 Reset (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B55 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B55)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1079](../functional_block_test_contact/example/example_1079/README.md) | PP-GND0 TEST-POINT3X5 (unmatched) |
| [B56 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B56)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1080](../functional_block_test_contact/example/example_1080/README.md) | PP-MISO0 TEST-POINT3X5 (unmatched) |
| [B57 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B57)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1081](../functional_block_test_contact/example/example_1081/README.md) | PP-RST0 TEST-POINT3X5 (unmatched) |
| [B58 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B58)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1082](../functional_block_test_contact/example/example_1082/README.md) | PP-SCK0 TEST-POINT3X5 (unmatched) |
| [B59 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B59)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1083](../functional_block_test_contact/example/example_1083/README.md) | TP-DTR0 TEST-POINT3X5 (unmatched) |
| [B60 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B60)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1084](../functional_block_test_contact/example/example_1084/README.md) | TP-RX0 TEST-POINT3X5 (unmatched) |
| [B61 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B61)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1085](../functional_block_test_contact/example/example_1085/README.md) | TP-TX0 TEST-POINT3X5 (unmatched) |
| [B62 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d5a61f&block=B62)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1086](../functional_block_test_contact/example/example_1086/README.md) | TP1 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The 8 MHz resonator serves U1. Breakaway contacts carry A1 temperature, A6 light and D3 motor nets. Check continuity after separation. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

62 blocks · 235 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm ATMEGA328 value versus ATMEGA168 device at U1 and the breakaway outline.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B48) | Serial programming | RXI and TXO reach U1. DTR couples through C4 to RST. Check S1 and FTDI_VCC. |
<!-- catalogue-blocks:end -->

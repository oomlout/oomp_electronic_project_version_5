# Hardware/Danger_Shield-v17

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

OOMP matched **1 of 32 eligible references (3.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 37 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL2 | Component family was inferred, but package size was not. |
| LED1 | Red | LED5MM | Component family was inferred, but package size was not. |
| LED2 | Yellow | LED5MM | Component family was inferred, but package size was not. |
| LED3 | Yellow | LED5MM | Component family was inferred, but package size was not. |
| R1 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R2 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R3 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R4 | 1M | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R5 | CdS | PHOTOCELL | Component family was inferred, but package size was not. |
| R6 | Slider3 | SLIDER | PCB pad count or mounting type conflicts with the inferred part. |
| R7 | Slider2 | SLIDER | PCB pad count or mounting type conflicts with the inferred part. |
| R8 | Slider1 | SLIDER | PCB pad count or mounting type conflicts with the inferred part. |
| R9 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R10 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R11 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R12 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R13 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R14 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R15 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R16 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| R30 | 10K | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | Button1 | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S2 | Button2 | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S3 | Button3 | TACTILE-PTH-12MM | No supported OOMP component family could be inferred. |
| S4 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| SG1 | BUZZER | BUZZER-12MM | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELD | DUEMILANOVE_VIAS | No supported OOMP component family could be inferred. |
| U2 | 74595NLS | DIL16 | No supported OOMP component family could be inferred. |
| U4 | TMP36 | TO-92 | No supported OOMP component family could be inferred. |
| U6 | 7-SEGMENT-DISPLAY-1{dblquote}-RED | 7-SEGMENT-1_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/DangerShield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_danger_shield_danger_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [input](../../navigation/board_pattern/input/README.md) / [shield](../../navigation/board_pattern/input/shield/README.md) / [sparkfun](../../navigation/board_pattern/input/shield/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Danger Shield modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Sensor](#sensor-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Logic](#logic-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Seven segment](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [seven_segment](../../navigation/functional_block/display/seven_segment/README.md) / [sparkfun](../../navigation/functional_block/display/seven_segment/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/display/seven_segment/sparkfun/spar_9831a2/README.md) | U6 7-SEGMENT-DISPLAY-1"-RED (unmatched) · R9 330 (unmatched) · R10 330 (unmatched) · R11 330 (unmatched) · R12 330 (unmatched) · R13 330 (unmatched) · R14 330 (unmatched) · R15 330 (unmatched) · R16 330 (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Light divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [light](../../navigation/functional_block/sensor/light/README.md) / [photoresistor](../../navigation/functional_block/sensor/light/photoresistor/README.md) / [sparkfun](../../navigation/functional_block/sensor/light/photoresistor/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/sensor/light/photoresistor/sparkfun/spar_9831a2/README.md) | R5 CdS (unmatched) · R30 10K (unmatched) |
| [B6 · TMP36](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [tmp36](../../navigation/functional_block/sensor/environmental/tmp36/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/tmp36/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/sensor/environmental/tmp36/sparkfun/spar_9831a2/README.md) | U4 TMP36 (unmatched) · C1 0.1uF (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/indicator/status/power/sparkfun/spar_9831a2/README.md) | LED1 Red (unmatched) · R1 330 (unmatched) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/indicator/activity/sparkfun/spar_9831a2/README.md) | LED2 Yellow (unmatched) · R3 330 (unmatched) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9831a2_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_9831a2_b5/README.md) | LED3 Yellow (unmatched) · R2 330 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/analog/resistor/sparkfun/spar_9831a2/README.md) | R4 1M (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/audio/buzzer/sparkfun/spar_9831a2/README.md) | SG1 BUZZER (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Serial cascade](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/connector/header/sparkfun/spar_9831a2/README.md) | [JP1 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B10 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [arduino](../../navigation/functional_block/connector/header/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/header/arduino/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/connector/header/arduino/sparkfun/spar_9831a2/README.md) | U1 ARDUINO_SHIELD (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Slider potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [slider_potentiometer](../../navigation/functional_block/input/slider_potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/slider_potentiometer/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/input/slider_potentiometer/sparkfun/spar_9831a2/README.md) | R8 Slider1 (unmatched) |
| [B12 · Slider potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [slider_potentiometer](../../navigation/functional_block/input/slider_potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/slider_potentiometer/sparkfun/README.md) / [spar_9831a2_b12](../../navigation/functional_block/input/slider_potentiometer/sparkfun/spar_9831a2_b12/README.md) | R7 Slider2 (unmatched) |
| [B13 · Slider potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [slider_potentiometer](../../navigation/functional_block/input/slider_potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/slider_potentiometer/sparkfun/README.md) / [spar_9831a2_b13](../../navigation/functional_block/input/slider_potentiometer/sparkfun/spar_9831a2_b13/README.md) | R6 Slider3 (unmatched) |
| [B14 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/input/switch/sparkfun/spar_9831a2/README.md) | S1 Button1 (unmatched) |
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_9831a2_b15](../../navigation/functional_block/input/switch/sparkfun/spar_9831a2_b15/README.md) | S2 Button2 (unmatched) |
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_9831a2_b16](../../navigation/functional_block/input/switch/sparkfun/spar_9831a2_b16/README.md) | S3 Button3 (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 74ls595](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [shift_register](../../navigation/functional_block/logic/shift_register/README.md) / [74ls595](../../navigation/functional_block/logic/shift_register/74ls595/README.md) / [sparkfun](../../navigation/functional_block/logic/shift_register/74ls595/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/logic/shift_register/74ls595/sparkfun/spar_9831a2/README.md) | U2 74LS595N (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_9831a2/README.md) | C2 0.1uF (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9831a2&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_9831a2](../../navigation/functional_block/programming/reset/sparkfun/spar_9831a2/README.md) | S4 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

74LS595N drives the display via R9 to R16. R4 links D2 to D9. A3 senses the CdS divider and A4 takes TMP36 output.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 119 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Serial cascade | U2 QH* feeds SERIAL_OUT. LATCH and CLOCK share U2 inputs. Pin 1 takes VCC. |
| [U1](oomp_normalized/presentation/functional_blocks.html#B10) | Shield host | A0 to A4 read controls and sensors. D3 feeds SG1. D4, D7 and D8 feed U2. D10 to D12 take buttons. |
<!-- catalogue-blocks:end -->

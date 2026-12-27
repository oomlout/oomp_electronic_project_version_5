# Hardware/SatUplink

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

OOMP matched **25 of 32 eligible references (78.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C6, C12, C14 | 5 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C8, C13 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C7, C10, C15 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C11, C16 | 3 | [`electronic_capacitor_0402_470_nano_farad`](https://oom.lt/electronic_capacitor_0402_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4 | 3 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | MIC5219-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | AP7311-1.8 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | 74HC4050 | SO016 | No supported OOMP component family could be inferred. |
| U4 | SPOT-CONNECT | SPOT-CONNECT | No supported OOMP component family could be inferred. |
| U5 | ARDUINO_SHIELD | DUEMILANOVE_VIAS | No supported OOMP component family could be inferred. |
| U6 | MIC5219-3.0 | SOT23-5 | No supported OOMP component family could be inferred. |
| U7 | MIC5219-3.0 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Run-SPOT-Run)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_shield](../../navigation/board_pattern/host_shield/README.md) / [arduino](../../navigation/board_pattern/host_shield/arduino/README.md) / [satellite](../../navigation/board_pattern/host_shield/arduino/satellite/README.md) / [sparkfun](../../navigation/board_pattern/host_shield/arduino/satellite/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Sat Uplink modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switched 3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521930](../../navigation/functional_block/power_supply/linear_regulator/mic521930/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic521930/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/power_supply/linear_regulator/mic521930/sparkfun/spar_501c71/README.md) | U6 MIC5219-3.0 (unmatched) · [C9 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C5 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B2 · Switched 3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521930](../../navigation/functional_block/power_supply/linear_regulator/mic521930/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic521930/sparkfun/README.md) / [spar_501c71_b2](../../navigation/functional_block/power_supply/linear_regulator/mic521930/sparkfun/spar_501c71_b2/README.md) | U7 MIC5219-3.0 (unmatched) · [C16 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) · [C15 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C14 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C13 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B3 · GPS 1.8V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap7311](../../navigation/functional_block/power_supply/linear_regulator/ap7311/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap7311/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/power_supply/linear_regulator/ap7311/sparkfun/spar_501c71/README.md) | U2 AP7311-1.8 (unmatched) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C12 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C8 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B7 · MIC5219-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic521933](../../navigation/functional_block/power_supply/linear_regulator/mic521933/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic521933/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/power_supply/linear_regulator/mic521933/sparkfun/spar_501c71/README.md) | U1 MIC5219-3.3 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/indicator/activity/sparkfun/spar_501c71/README.md) | [LED2 Blue](https://oom.lt/electronic_led_0603_blue) · [R3 330](https://oom.lt/electronic_resistor_0402_330_ohm) · SJ2 SOLDERJUMPERTRACE (unmatched) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_501c71_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_501c71_b5/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R4 330](https://oom.lt/electronic_resistor_0402_330_ohm) · SJ1 SOLDERJUMPERTRACE (unmatched) |
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/indicator/status/power/sparkfun/spar_501c71/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R1 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/analog/capacitor/sparkfun/spar_501c71/README.md) | [C11 470nF](https://oom.lt/electronic_capacitor_0402_470_nano_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Radio](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/communication/radio/sparkfun/spar_501c71/README.md) | U4 SPOT-CONNECT (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Enable pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_pulldown](../../navigation/functional_block/configuration/enable_pulldown/README.md) / [sparkfun](../../navigation/functional_block/configuration/enable_pulldown/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/configuration/enable_pulldown/sparkfun/spar_501c71/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/connector/arduino/sparkfun/spar_501c71/README.md) | U5 ARDUINO_SHIELD (unmatched) |
| [B12 · GPS and PIC rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/connector/header/sparkfun/spar_501c71/README.md) | [JP2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B13 · Satellite UART and control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_501c71_b13](../../navigation/functional_block/connector/header/sparkfun/spar_501c71_b13/README.md) | [JP8 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 74hc4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/74hc4050/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/level_translation/integrated/74hc4050/sparkfun/spar_501c71/README.md) | U3 74HC4050 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP2 exposes four distinct rails. JP8 carries PWRCTL, serial and ON. U3 translates ON and RX toward U4 while SPOT-TX-3V goes directly to the shield. PWRCTL is shared by three regulators.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 159 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B12) | GPS and PIC rails | The 1.8V-GPS, 3.3V, 3V-GPS and 3V-PIC outputs share a ground contact. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B13) | Satellite UART and control | SPOT-RX-5V and SPOT-TX-3V accompany ON-5V, PWRCTL, 5V and ground. |
<!-- catalogue-blocks:end -->

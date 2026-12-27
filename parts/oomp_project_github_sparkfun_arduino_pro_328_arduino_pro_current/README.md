# Hardware/Arduino-Pro-v16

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

OOMP matched **23 of 34 eligible references (67.6%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C10 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R6 | 3 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$3, U$9, U$10 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| B1 | BUZZER | BUZZER-12MM-NS-KIT | No supported OOMP component family could be inferred. |
| F1 | 500mA-PTC | PTC-1206 | No supported OOMP component family could be inferred. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP3 | ISP | 2X3 | No supported OOMP component family could be inferred. |
| JP4 | POWER_JACKPTH | POWER_JACK_PTH | No supported OOMP component family could be inferred. |
| JP9 | Program | 1X06-SMD | PCB pad count or mounting type conflicts with the inferred part. |
| Q1 | RESONATORSMD | RESONATOR-SMD | Component family was inferred, but package size was not. |
| S1 | Select | SWITCH-SPST-SMD-A | No supported OOMP component family could be inferred. |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Arduino_Pro_328)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_arduino_pro_328_arduino_pro_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/avr/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Arduino Pro modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Protection](#protection-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/programming/reset/sparkfun/spar_32d0db/README.md) | S2 Reset (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · SJ1 SOLDERJUMPERNC3 (unmatched) |
| [B23 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/programming/isp/sparkfun/spar_32d0db/README.md) | JP3 ISP (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/indicator/activity/sparkfun/spar_32d0db/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/indicator/status/power/sparkfun/spar_32d0db/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R11 4.7K](https://oom.lt/electronic_resistor_0402_4700_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ATMEGA328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_32d0db/README.md) | U1 ATMEGA328 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_32d0db/README.md) | U2 3.3V (unmatched) · [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_e8b4db](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_e8b4db/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_66f9ca](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_66f9ca/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B22 · Rail selector](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [rail_selector](../../navigation/functional_block/power_supply/rail_selector/README.md) / [sparkfun](../../navigation/functional_block/power_supply/rail_selector/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/power_supply/rail_selector/sparkfun/spar_32d0db/README.md) | S1 Select (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_32d0db/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B7 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/analog/resistor/sparkfun/spar_32d0db/README.md) | [R1 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |
| [B8 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_32d0db_b8](../../navigation/functional_block/analog/resistor/sparkfun/spar_32d0db_b8/README.md) | [R3 1K](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/audio/buzzer/sparkfun/spar_32d0db/README.md) | B1 BUZZER (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/clock/resonator/sparkfun/spar_32d0db/README.md) | Q1 RESONATORSMD (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/connector/battery/sparkfun/spar_32d0db/README.md) | JP1 LiPo (unmatched) |
| [B12 · Analog inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/connector/header/sparkfun/spar_32d0db/README.md) | [J2 Analog](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B13 · GPIO and UART](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_32d0db_b13](../../navigation/functional_block/connector/header/sparkfun/spar_32d0db_b13/README.md) | [J1 Digital](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B14 · Battery contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_32d0db_b14](../../navigation/functional_block/connector/header/sparkfun/spar_32d0db_b14/README.md) | [JP6 External](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B15 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_32d0db_b15](../../navigation/functional_block/connector/header/sparkfun/spar_32d0db_b15/README.md) | [JP7 External](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B16 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_32d0db_b16](../../navigation/functional_block/connector/header/sparkfun/spar_32d0db_b16/README.md) | [J3 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B17 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_32d0db_b17](../../navigation/functional_block/connector/header/sparkfun/spar_32d0db_b17/README.md) | [J4 POWER](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B18 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/connector/power/sparkfun/spar_32d0db/README.md) | JP4 POWER_JACKPTH (unmatched) |
| [B19 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/connector/uart/sparkfun/spar_32d0db/README.md) | JP9 Program (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=32d0db&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_32d0db](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_32d0db/README.md) | F1 500mA-PTC (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP9 carries UART and DTR through SJ1 and C2. J1 exposes the MCU UART side. J2 and J3 bring out analog and SPI. JP3 is ISP. S1 selects LIPO or RAW through F1. B1 spans D4 and D5.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 128 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B12) | Analog inputs | All six analog lines from channel 0 through channel 5 reach the AVR. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B13) | GPIO and UART | RX-IP and TX-OP reach the AVR side of R1 and R3 beside D2 to D7. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B14) | Battery contacts | LIPO and ground repeat the JP1 battery connection upstream of S1. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Exposes GND, RAW |
| [J3](oomp_normalized/presentation/functional_blocks.html#B16) | SPI access | Access the synchronous serial bus · Exposes AREF, D8, D9, D10, GND, MISO, MOSI and more · connects to U1 ATMEGA328 / JP3 ISP |
| [J4](oomp_normalized/presentation/functional_blocks.html#B17) | Control and status | Use the control or status pins · Exposes GND, RESET, VCC, VIN · connects to S2 Reset / C2 0.1uF |
<!-- catalogue-blocks:end -->

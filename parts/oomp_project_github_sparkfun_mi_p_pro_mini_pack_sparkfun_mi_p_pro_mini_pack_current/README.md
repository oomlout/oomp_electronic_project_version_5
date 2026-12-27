# Hardware/Sparkfun_MiP_ProMini-Pack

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

OOMP matched **29 of 35 eligible references (82.9%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 49 other references. The PCB contains 53 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C10 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13, C19 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5, JP8, JP9 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP10 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP11 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R9, R10, R11 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| F1 | PTCSMD | PTC-1206 | No supported OOMP component family could be inferred. |
| Q1 | 8MHz | RESONATOR-SMD | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | ATMEGA328 | TQFP32-08 | No supported OOMP component family could be inferred. |
| U2 | MIC5205 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | TS3USB221A | QFN-10-RSE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MiP_ProMini-Pack)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mi_p_pro_mini_pack_sparkfun_mi_p_pro_mini_pack_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu_breakout](../../navigation/board_pattern/mcu_breakout/README.md) / [avr](../../navigation/board_pattern/mcu_breakout/avr/README.md) / [sparkfun](../../navigation/board_pattern/mcu_breakout/avr/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Sparkfun Mi P Pro Mini Pack modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Protection](#protection-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Serial selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [multiplexer](../../navigation/functional_block/communication/uart/multiplexer/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/multiplexer/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/communication/uart/multiplexer/sparkfun/spar_43bf0b/README.md) | U3 TS3USB221A (unmatched) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R10 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R11 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · SJ5 D2 Jumper (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/programming/reset/sparkfun/spar_43bf0b/README.md) | S1 Reset (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_40d394_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_40d394_b3/README.md) | [D4 GREEN](https://oom.lt/electronic_led_0603_green) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/indicator/activity/sparkfun/spar_43bf0b/README.md) | [D3 Green](https://oom.lt/electronic_led_0603_green) · [R6 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ATMEGA328](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [atmega328](../../navigation/functional_block/controller/microcontroller/atmega328/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/controller/microcontroller/atmega328/sparkfun/spar_43bf0b/README.md) | U1 ATMEGA328 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · MIC5205](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/power_supply/linear_regulator/mic5205/sparkfun/spar_43bf0b/README.md) | U2 MIC5205 (unmatched) · [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C19 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B26 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_9cb623](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_9cb623/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_9cb623](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_9cb623/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_43bf0b/README.md) | R1 DNP (unmatched) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_43bf0b_b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_43bf0b_b8/README.md) | R3 DNP (unmatched) |
| [B9 · Reference filter](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [reference_filter](../../navigation/functional_block/analog/reference_filter/README.md) / [sparkfun](../../navigation/functional_block/analog/reference_filter/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/analog/reference_filter/sparkfun/spar_43bf0b/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/clock/resonator/sparkfun/spar_43bf0b/README.md) | Q1 8MHz (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/configuration/strap/sparkfun/spar_43bf0b/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_43bf0b_b12](../../navigation/functional_block/configuration/strap/sparkfun/spar_43bf0b_b12/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_43bf0b_b13](../../navigation/functional_block/configuration/strap/sparkfun/spar_43bf0b_b13/README.md) | SJ3 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_43bf0b_b14](../../navigation/functional_block/configuration/strap/sparkfun/spar_43bf0b_b14/README.md) | SJ4 JUMPER-PAD-3-2OF3_NC_BY_PASTE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Control and status](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/connector/header/sparkfun/spar_43bf0b/README.md) | [JP10 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · A4 and A5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_8682bf_b12](../../navigation/functional_block/connector/header/sparkfun/spar_8682bf_b12/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B17 · Additional analog inputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_43bf0b_b17](../../navigation/functional_block/connector/header/sparkfun/spar_43bf0b_b17/README.md) | [JP3 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B18 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_43bf0b_b18](../../navigation/functional_block/connector/header/sparkfun/spar_43bf0b_b18/README.md) | [JP4 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B19 · Ground access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_43bf0b_b18](../../navigation/functional_block/connector/header/sparkfun/spar_43bf0b_b18/README.md) | [JP5 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B20 · Selectable power rows](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_43bf0b_b20](../../navigation/functional_block/connector/header/sparkfun/spar_43bf0b_b20/README.md) | [JP8 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B21 · Selectable power rows](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_43bf0b_b21](../../navigation/functional_block/connector/header/sparkfun/spar_43bf0b_b21/README.md) | [JP9 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B22 · SPI access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_43bf0b_b22](../../navigation/functional_block/connector/header/sparkfun/spar_43bf0b_b22/README.md) | [JP6 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B23 · UART serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_8682bf_b14](../../navigation/functional_block/connector/header/sparkfun/spar_8682bf_b14/README.md) | [JP7 M12PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B24 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/connector/jst/sparkfun/spar_43bf0b/README.md) | [JP11 M04JST](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) (candidate) |
| [B25 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/connector/uart/sparkfun/spar_43bf0b/README.md) | [JP1 FTDI Basic](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43bf0b&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_43bf0b](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_43bf0b/README.md) | F1 PTCSMD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 takes programming UART and DTR. JP11 takes MiP serial. JP7 exposes the common UART and JP6 SPI. JP4 and JP5 carry only ground. SJ5 links D2 to SELECT.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

28 blocks · 179 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP10](oomp_normalized/presentation/functional_blocks.html#B15) | Control and status | Use the control or status pins · Exposes SELECT · connects to R5 10K / SJ5 D2 Jumper |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B16) | A4 and A5 | These two analog pins also support the I2C pair. Both have a resistor to VCC. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B17) | Additional analog inputs | A6 and A7 extend the A0 to A3 row on JP6. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B18) | Ground access | Connect the common return · Exposes GND |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B19) | Ground access | Connect the common return · Exposes GND |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B20) | Selectable power rows | Pins 1 to 4 connect to SJ4 and pins 5 to 8 to SJ2. Both groups have VIN and VCC options. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B21) | Selectable power rows | Pins 1 to 4 connect to SJ3 and pins 5 to 8 to SJ1. Both groups have VIN and VCC options. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B22) | SPI access | Access the synchronous serial bus · Exposes A0, A1, A2, A3, D10, GND, MISO and more · connects to U1 ATMEGA328 / C2 0.1uF |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B23) | UART serial | Connect serial transmit and receive lines · Exposes D2, D3, D4, D5, D6, D7, D8 and more · connects to U1 ATMEGA328 / U3 TS3USB221A |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | UART serial | Connect serial transmit and receive lines · Exposes DTR, GND, RXI_PROG, TXO_PROG, VCC · connects to C2 0.1uF / R8 1K |
<!-- catalogue-blocks:end -->

# Hardware/Simon_Tilts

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

OOMP matched **6 of 29 eligible references (20.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP5, JP6, JP7 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| BAT2 | AA | BATTERY-AA-KIT | No supported OOMP component family could be inferred. |
| C1 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| C2 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| JP3 | AVR_SPI_PRG_6NS | 2X3-NS | No supported OOMP component family could be inferred. |
| LED0 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED1 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED2 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED3 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED4 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| LED5 | LED5MM-KIT | LED5MM-KIT | Component family was inferred, but package size was not. |
| R1 | 10K | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R2 | 100 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R3 | 330 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R4 | 330 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| R5 | 330 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| S1 | Power | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| S2 | SWITCH-SPDTKIT | SWITCH-SPDT_KIT | No supported OOMP component family could be inferred. |
| SG1 | BUZZER | BUZZER-12MM-KIT | No supported OOMP component family could be inferred. |
| U$4 | TILT_SENSORV5 | TILT_SENSOR_V5 | No supported OOMP component family could be inferred. |
| U$5 | TILT_SENSORV5 | TILT_SENSOR_V5 | No supported OOMP component family could be inferred. |
| U$6 | TILT_SENSORV5 | TILT_SENSOR_V5 | No supported OOMP component family could be inferred. |
| U$7 | AVR-MEGA8-P-KEYED-14 | DIL28-3_KEYED-14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Simon_Tilts)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_simon_tilts_simon_tilts_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [game](../../navigation/board_pattern/controller/game/README.md) / [sparkfun](../../navigation/board_pattern/controller/game/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Simon Tilts modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Battery](#battery-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Serial reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/programming/reset/sparkfun/spar_f95a45/README.md) | R1 10K (unmatched) · C2 0.1uF (unmatched) |
| [B24 · Debug port](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [sparkfun](../../navigation/functional_block/programming/debug_port/sparkfun/README.md) / [spar_39bdac](../../navigation/functional_block/programming/debug_port/sparkfun/spar_39bdac/README.md) | JP3 AVR_SPI_PRG_6NS (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LED polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_39bdac](../../navigation/functional_block/indicator/status/sparkfun/spar_39bdac/README.md) | LED0 LED5MM-KIT (unmatched) · SJ1 SOLDERJUMPER_2WAYS (unmatched) · SJ2 SOLDERJUMPER_2WAYS (unmatched) |
| [B3 · LED polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_39bdac_b3](../../navigation/functional_block/indicator/status/sparkfun/spar_39bdac_b3/README.md) | LED1 LED5MM-KIT (unmatched) · SJ3 SOLDERJUMPER_2WAYS (unmatched) · SJ4 SOLDERJUMPER_2WAYS (unmatched) |
| [B4 · LED polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_39bdac_b4](../../navigation/functional_block/indicator/status/sparkfun/spar_39bdac_b4/README.md) | LED2 LED5MM-KIT (unmatched) · SJ5 SOLDERJUMPER_2WAYS (unmatched) · SJ6 SOLDERJUMPER_2WAYS (unmatched) |
| [B5 · LED polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_39bdac_b5](../../navigation/functional_block/indicator/status/sparkfun/spar_39bdac_b5/README.md) | LED3 LED5MM-KIT (unmatched) · SJ7 SOLDERJUMPER_2WAYS (unmatched) · SJ8 SOLDERJUMPER_2WAYS (unmatched) |
| [B6 · LED polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_39bdac_b6](../../navigation/functional_block/indicator/status/sparkfun/spar_39bdac_b6/README.md) | LED4 LED5MM-KIT (unmatched) · SJ9 SOLDERJUMPER_2WAYS (unmatched) · SJ10 SOLDERJUMPER_2WAYS (unmatched) |
| [B7 · LED polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/sparkfun/README.md) / [spar_39bdac_b7](../../navigation/functional_block/indicator/status/sparkfun/spar_39bdac_b7/README.md) | LED5 LED5MM-KIT (unmatched) · SJ11 SOLDERJUMPER_2WAYS (unmatched) · SJ12 SOLDERJUMPER_2WAYS (unmatched) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · AVR-MEGA8-P-KEYED-14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [avr](../../navigation/functional_block/controller/microcontroller/avr/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/avr/sparkfun/README.md) / [spar_39bdac](../../navigation/functional_block/controller/microcontroller/avr/sparkfun/spar_39bdac/README.md) | U$7 AVR-MEGA8-P-KEYED-14 (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · TILT_SENSORV5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [tilt](../../navigation/functional_block/sensor/motion/tilt/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/tilt/sparkfun/README.md) / [spar_39bdac](../../navigation/functional_block/sensor/motion/tilt/sparkfun/spar_39bdac/README.md) | U$4 TILT_SENSORV5 (unmatched) |
| [B10 · TILT_SENSORV5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [tilt](../../navigation/functional_block/sensor/motion/tilt/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/tilt/sparkfun/README.md) / [spar_39bdac_b10](../../navigation/functional_block/sensor/motion/tilt/sparkfun/spar_39bdac_b10/README.md) | U$5 TILT_SENSORV5 (unmatched) |
| [B11 · TILT_SENSORV5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [tilt](../../navigation/functional_block/sensor/motion/tilt/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/tilt/sparkfun/README.md) / [spar_39bdac_b11](../../navigation/functional_block/sensor/motion/tilt/sparkfun/spar_39bdac_b11/README.md) | U$6 TILT_SENSORV5 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_39bdac](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_39bdac/README.md) | R2 100 (unmatched) |
| [B13 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_39bdac_b13](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_39bdac_b13/README.md) | R3 330 (unmatched) |
| [B14 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_39bdac_b14](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_39bdac_b14/README.md) | R4 330 (unmatched) |
| [B15 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_39bdac_b15](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_39bdac_b15/README.md) | R5 330 (unmatched) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Buzzer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [buzzer](../../navigation/functional_block/audio/buzzer/README.md) / [sparkfun](../../navigation/functional_block/audio/buzzer/sparkfun/README.md) / [spar_39bdac](../../navigation/functional_block/audio/buzzer/sparkfun/spar_39bdac/README.md) | SG1 BUZZER (unmatched) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Holder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/battery/holder/sparkfun/spar_f95a45/README.md) | BAT1 AA (unmatched) |
| [B18 · Holder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_f95a45_b7](../../navigation/functional_block/battery/holder/sparkfun/spar_f95a45_b7/README.md) | BAT2 AA (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_39bdac](../../navigation/functional_block/connector/header/sparkfun/spar_39bdac/README.md) | [JP4 M09](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |
| [B20 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/connector/header/sparkfun/spar_f95a45/README.md) | [JP1 Serial](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/input/switch/sparkfun/spar_f95a45/README.md) | S1 Power (unmatched) |
| [B22 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_39bdac](../../navigation/functional_block/input/switch/sparkfun/spar_39bdac/README.md) | S2 SWITCH-SPDTKIT (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39bdac&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_f95a45](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_f95a45/README.md) | C1 0.1uF (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

TILT-0 through TILT-2 have separate pull-ups. S2 links the buzzer to SCK. Verify both links per LED.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 134 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B19) | Digital I/O | A3–5, D9, PB6, PB7 and MOSI reach the AVR. MOSI alone is a partial bus. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Serial access | RX-I and TX-O reach the AVR. DTR couples through C2. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B24) | Serial programming | MISO, MOSI and SCK share the programming rows with reset, supply and ground. |
<!-- catalogue-blocks:end -->

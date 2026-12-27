# Hardware/SparkFun_Servo_Trigger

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

OOMP matched **12 of 19 eligible references (63.2%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C5 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3, JP4 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| JP9 | AVR_SPI_PRG_6PTH | 2X3 | No supported OOMP component family could be inferred. |
| R1 | 10k | TRIMPOT_5MM | PCB pad count or mounting type conflicts with the inferred part. |
| R2 | 10k | TRIMPOT_5MM | PCB pad count or mounting type conflicts with the inferred part. |
| R3 | 10k | TRIMPOT_5MM | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | ATTINY84 | SO14 | No supported OOMP component family could be inferred. |
| Y1 | 16MHZ | RESONATOR-SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Servo_Trigger)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_servo_trigger_spark_fun_servo_trigger_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [servo_controller](../../navigation/board_pattern/servo_controller/README.md) / [sparkfun](../../navigation/board_pattern/servo_controller/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Servo Trigger modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Controller](#controller-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Test](#test-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Mode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [sparkfun](../../navigation/functional_block/configuration/mode/sparkfun/README.md) / [spar_9c99c2](../../navigation/functional_block/configuration/mode/sparkfun/spar_9c99c2/README.md) | SJ1 N.O. (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Polarity](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [sparkfun](../../navigation/functional_block/configuration/mode/sparkfun/README.md) / [spar_9c99c2_b2](../../navigation/functional_block/configuration/mode/sparkfun/spar_9c99c2_b2/README.md) | SJ2 N.O. (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ATTINY84](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny84](../../navigation/functional_block/controller/microcontroller/attiny84/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/README.md) / [spar_9c99c2](../../navigation/functional_block/controller/microcontroller/attiny84/sparkfun/spar_9c99c2/README.md) | U1 ATTINY84 (unmatched) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Resonator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [resonator](../../navigation/functional_block/clock/resonator/README.md) / [sparkfun](../../navigation/functional_block/clock/resonator/sparkfun/README.md) / [spar_9c99c2](../../navigation/functional_block/clock/resonator/sparkfun/spar_9c99c2/README.md) | Y1 16MHZ (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Trigger input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9c99c2](../../navigation/functional_block/connector/header/sparkfun/spar_9c99c2/README.md) | [JP1 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B6 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9c99c2_b6](../../navigation/functional_block/connector/header/sparkfun/spar_9c99c2_b6/README.md) | [JP3 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B7 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9c99c2_b6](../../navigation/functional_block/connector/header/sparkfun/spar_9c99c2_b6/README.md) | [JP4 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Servo PWM](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9c99c2_b8](../../navigation/functional_block/connector/header/sparkfun/spar_9c99c2_b8/README.md) | [JP2 SERVO-OUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [potentiometer](../../navigation/functional_block/input/potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/potentiometer/sparkfun/README.md) / [spar_9c99c2](../../navigation/functional_block/input/potentiometer/sparkfun/spar_9c99c2/README.md) | R1 10k (unmatched) |
| [B10 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [potentiometer](../../navigation/functional_block/input/potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/potentiometer/sparkfun/README.md) / [spar_9c99c2_b10](../../navigation/functional_block/input/potentiometer/sparkfun/spar_9c99c2_b10/README.md) | R2 10k (unmatched) |
| [B11 · Potentiometer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [potentiometer](../../navigation/functional_block/input/potentiometer/README.md) / [sparkfun](../../navigation/functional_block/input/potentiometer/sparkfun/README.md) / [spar_9c99c2_b11](../../navigation/functional_block/input/potentiometer/sparkfun/spar_9c99c2_b11/README.md) | R3 10k (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a6fd92](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a6fd92/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_9c99c2](../../navigation/functional_block/programming/isp/sparkfun/spar_9c99c2/README.md) | JP9 AVR_SPI_PRG_6PTH (unmatched) |
| [B14 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_9c99c2](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_9c99c2/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_9c99c2](../../navigation/functional_block/test/contact/sparkfun/spar_9c99c2/README.md) | TP1 TEST-POINT3X4 (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_9c99c2_b16](../../navigation/functional_block/test/contact/sparkfun/spar_9c99c2_b16/README.md) | TP2 TEST-POINT3X4 (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9c99c2&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_9c99c2_b17](../../navigation/functional_block/test/contact/sparkfun/spar_9c99c2_b17/README.md) | TP3 TEST-POINT3X4 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 takes BTN, JP2 has PWM shared with ISP MOSI at JP9 and JP3/4 repeat VCC. A, B and T wipers reach TP1 to TP3. SJ1 and SJ2 set mode and polarity separately.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 58 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Trigger input | BTN and ground allow an external trigger contact. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B6) | Power rails | Exposes GND, VCC |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B7) | Power rails | Exposes GND, VCC |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | Servo PWM | MOSI/PWM is shared with programming header JP9. VCC and ground accompany the signal. |
<!-- catalogue-blocks:end -->

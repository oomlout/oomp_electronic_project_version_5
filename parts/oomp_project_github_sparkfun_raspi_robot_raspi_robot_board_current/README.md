# hardware/RaspiRobot_Board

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

OOMP matched **6 of 26 eligible references (23.1%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP3, JP4, JP5, JP6 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7, JP8 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C2 | 220uF | CPOL-RADIAL-100UF-25V | Component family was inferred, but package size was not. |
| C3 | 0.1uF | CAP-PTH-SMALL-KIT | Component family was inferred, but package size was not. |
| IC1 | L293D | DIL16 | No supported OOMP component family could be inferred. |
| IC2 | LM2940CT-5.0 | TO220-IGO | No supported OOMP component family could be inferred. |
| IC3 | 7406N | DIL14 | No supported OOMP component family could be inferred. |
| J1 | POWER_JACKPTH_LOCK | POWER_JACK_PTH_LOCK | No supported OOMP component family could be inferred. |
| JP1 | M023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | No supported OOMP component family could be inferred. |
| JP2 | M023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | No supported OOMP component family could be inferred. |
| JP9 | M13X22X13 | 2X13 | No supported OOMP component family could be inferred. |
| LED1 | green | LED3MM | Component family was inferred, but package size was not. |
| LED2 | yellow | LED3MM | Component family was inferred, but package size was not. |
| R1 | 270 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R2 | 270 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R3 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R4 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R5 | 270 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R6 | 470 | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R7 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |
| R8 | 1k | AXIAL-0.3EZ | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RaspiRobot)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [sparkfun](../../navigation/board_pattern/driver/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Raspi Robot Board modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Drive](#drive-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Logic supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lm2940](../../navigation/functional_block/power_supply/linear_regulator/lm2940/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/lm2940/sparkfun/README.md) / [spar_089c8d](../../navigation/functional_block/power_supply/linear_regulator/lm2940/sparkfun/spar_089c8d/README.md) | IC2 LM2940CT-5.0 (unmatched) · C2 220uF (unmatched) · C1 100uF (unmatched) · C3 0.1uF (unmatched) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Dual bridge](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [l293](../../navigation/functional_block/drive/motor/l293/README.md) / [sparkfun](../../navigation/functional_block/drive/motor/l293/sparkfun/README.md) / [spar_089c8d](../../navigation/functional_block/drive/motor/l293/sparkfun/spar_089c8d/README.md) | IC1 L293D (unmatched) · R7 1k (unmatched) · R8 1k (unmatched) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Serial access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [uart](../../navigation/functional_block/communication/uart/README.md) / [sparkfun](../../navigation/functional_block/communication/uart/sparkfun/README.md) / [spar_089c8d](../../navigation/functional_block/communication/uart/sparkfun/spar_089c8d/README.md) | [JP8 UART](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) · R5 270 (unmatched) · R6 470 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_089c8d](../../navigation/functional_block/indicator/activity/sparkfun/spar_089c8d/README.md) | LED1 green (unmatched) · R1 270 (unmatched) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_089c8d_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_089c8d_b5/README.md) | LED2 yellow (unmatched) · R2 270 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_089c8d](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_089c8d/README.md) | R3 1k (unmatched) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_089c8d_b7](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_089c8d_b7/README.md) | R4 1k (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Host I²C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_089c8d](../../navigation/functional_block/connector/header/sparkfun/spar_089c8d/README.md) | [JP7 I2C](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Inverter output 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_089c8d_b9](../../navigation/functional_block/connector/header/sparkfun/spar_089c8d_b9/README.md) | [JP5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B10 · Inverter output 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_089c8d_b10](../../navigation/functional_block/connector/header/sparkfun/spar_089c8d_b10/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B11 · Robot host](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_089c8d_b11](../../navigation/functional_block/connector/header/sparkfun/spar_089c8d_b11/README.md) | JP9 M13X22X13 (unmatched) |
| [B12 · Switch 1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_089c8d_b12](../../navigation/functional_block/connector/header/sparkfun/spar_089c8d_b12/README.md) | [JP3 SW1](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B13 · Switch 2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_089c8d_b13](../../navigation/functional_block/connector/header/sparkfun/spar_089c8d_b13/README.md) | [JP4 SW2](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [sparkfun](../../navigation/functional_block/connector/power/sparkfun/README.md) / [spar_41e253](../../navigation/functional_block/connector/power/sparkfun/spar_41e253/README.md) | J1 POWER_JACKPTH_LOCK (unmatched) |
| [B15 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_089c8d](../../navigation/functional_block/connector/terminal/sparkfun/spar_089c8d/README.md) | JP1 M023.5MM_LOCK (unmatched) |
| [B16 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [sparkfun](../../navigation/functional_block/connector/terminal/sparkfun/README.md) / [spar_089c8d_b16](../../navigation/functional_block/connector/terminal/sparkfun/spar_089c8d_b16/README.md) | JP2 M023.5MM_LOCK (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 7406](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [7406](../../navigation/functional_block/logic/inverter/7406/README.md) / [sparkfun](../../navigation/functional_block/logic/inverter/7406/sparkfun/README.md) / [spar_089c8d](../../navigation/functional_block/logic/inverter/7406/sparkfun/spar_089c8d/README.md) | IC3 7406N (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC3 request gate P maps GND and VCC to 7 and 14. IC1 logic uses VCC and motor stage VIN. R5 links JP8.2 to RX, with R6 to ground at JP8.2. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 108 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP8](oomp_normalized/presentation/functional_blocks.html#B3) | Host serial | TX reaches JP9 directly. Pin 2 reaches RX via 270 ohms and GND via 470 ohms. Pin 3 is VCC. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B8) | Host I²C | SDA and SCL reach JP9 pins 3 and 5. Pins 1 and 4 are 3.3V and ground. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B9) | Inverter output 1 | IC3 gate C output reaches pin 1. Pin 2 carries VCC. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B10) | Inverter output 2 | IC3 gate D output reaches pin 1. Pin 2 carries VCC. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B11) | Robot host | SDA/SCL, TX/RX, switch and LED lines, C/D, bridge enables and 1A/3A reach the host. VCC differs from 3.3V. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Switch 1 | SW1 reaches JP9 and a 1k pull to 3.3V via R3. Pin 1 is ground. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B13) | Switch 2 | SW2 reaches JP9 and a 1k pull to 3.3V via R4. Pin 1 is ground. |
<!-- catalogue-blocks:end -->

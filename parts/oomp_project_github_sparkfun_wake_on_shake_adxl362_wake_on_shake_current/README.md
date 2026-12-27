# Hardware/ADXL362WakeOnShake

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

OOMP matched **11 of 20 eligible references (55.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | RB751 | SOD-523 | Component family was inferred, but package size was not. |
| D2 | RB751 | SOD-523 | Component family was inferred, but package size was not. |
| J1 | PROG_HDR | 2X3 | No supported OOMP component family could be inferred. |
| JP1 | FTDI_DEVICE | FTDI_DEVICE_SIDE | No supported OOMP component family could be inferred. |
| JP2 | M02-JST-2MM-SMT | JST-2-SMD | No supported OOMP component family could be inferred. |
| Q1 | IRF7509 | MSOP8 | Component family was inferred, but package size was not. |
| U1 | ADXL362 | ADXL362-1_1 | No supported OOMP component family could be inferred. |
| U2 | ATTINY2313A | SOP20W | No supported OOMP component family could be inferred. |
| U3 | ADP160-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Wake_on_shake)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [motion_switch](../../navigation/board_pattern/motion_switch/README.md) / [sparkfun](../../navigation/board_pattern/motion_switch/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="ADXL362 Wake On Shake modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Controller](#controller-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Programming](#programming-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Motion switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/load_switch/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/power_supply/load_switch/sparkfun/spar_fd0a22/README.md) | Q1 IRF7509 (unmatched) · [R1 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [R2 1M](https://oom.lt/electronic_resistor_0603_1000000_ohm) · [D1 RB751](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) · [D2 RB751](https://oom.lt/electronic_diode_schottky_sod_523) (candidate) |
| [B3 · ADP160-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adp160](../../navigation/functional_block/power_supply/linear_regulator/adp160/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/adp160/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/power_supply/linear_regulator/adp160/sparkfun/spar_fd0a22/README.md) | U3 ADP160-3.3 (unmatched) · [C4 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fd0a22/README.md) | [C1 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_fd0a22_b12](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_fd0a22_b12/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · ATTINY2313A](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny2313](../../navigation/functional_block/controller/microcontroller/attiny2313/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny2313/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/controller/microcontroller/attiny2313/sparkfun/spar_fd0a22/README.md) | U2 ATTINY2313A (unmatched) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · ADXL362](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [adxl362](../../navigation/functional_block/sensor/motion/adxl362/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/adxl362/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/sensor/motion/adxl362/sparkfun/spar_fd0a22/README.md) | U1 ADXL362 (unmatched) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_fd0a22/README.md) | [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/connector/battery/sparkfun/spar_fd0a22/README.md) | JP2 M02-JST-2MM-SMT (unmatched) |
| [B7 · Battery access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/connector/header/sparkfun/spar_fd0a22/README.md) | [JP5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B8 · Switched output and override](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fd0a22_b8](../../navigation/functional_block/connector/header/sparkfun/spar_fd0a22_b8/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B9 · AVR digital I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fd0a22_b9](../../navigation/functional_block/connector/header/sparkfun/spar_fd0a22_b9/README.md) | [JP7 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B10 · Uart](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [sparkfun](../../navigation/functional_block/connector/uart/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/connector/uart/sparkfun/spar_fd0a22/README.md) | JP1 FTDI_DEVICE (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Isp](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [isp](../../navigation/functional_block/programming/isp/README.md) / [sparkfun](../../navigation/functional_block/programming/isp/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/programming/isp/sparkfun/spar_fd0a22/README.md) | J1 PROG_HDR (unmatched) |
| [B14 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_fd0a22](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_fd0a22/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 exposes SPI shared with ADXL362 plus reset. JP1 takes UART, JP7 GPIO and JP3 VOUT and OVERRIDE. ACTIVE and OVERRIDE reach Q1 independently.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 87 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP5](oomp_normalized/presentation/functional_blocks.html#B7) | Battery access | Access the battery connections · Exposes GND, V_BATT |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Switched output and override | VOUT comes from Q1. OVERRIDE reaches the gate through D1. Ground is shared. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B9) | AVR digital I/O | The five pins reach PB0 through PB3 and PD6. |
<!-- catalogue-blocks:end -->

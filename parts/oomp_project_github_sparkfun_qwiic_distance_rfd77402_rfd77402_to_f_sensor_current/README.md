# Hardware/RFD77402_ToF_Sensor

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

OOMP matched **6 of 11 eligible references (54.5%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| MK1, MK2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | QWIIC_CONNECTORJS-1MM | Connectors:1X04_1MM_RA | No supported OOMP component family could be inferred. |
| J2 | QWIIC_CONNECTORJS-1MM | Connectors:1X04_1MM_RA | No supported OOMP component family could be inferred. |
| J3 | CONN_01 | Connectors:1X01 | Component family was inferred, but package size was not. |
| J4 | I2C_STANDARD | Connectors:1X04 | No supported OOMP component family could be inferred. |
| U1 | RFD77402 | Silicon-Custom:RFD77402 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_Distance_RFD77402)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95e860) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_distance_rfd77402_rfd77402_to_f_sensor_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="RFD77402 To F Sensor modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RFD77402](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95e860&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [optical](../../navigation/functional_block/sensor/optical/README.md) / [rfd77402](../../navigation/functional_block/sensor/optical/rfd77402/README.md) / [sparkfun](../../navigation/functional_block/sensor/optical/rfd77402/sparkfun/README.md) / [spar_95e860](../../navigation/functional_block/sensor/optical/rfd77402/sparkfun/spar_95e860/README.md) | U1 RFD77402 (unmatched) · [C1 0.1UF-0603-25V-_+80_-20%_](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 4.7UF0603](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I2C pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95e860&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_95e860](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_95e860/README.md) | [R1 4.7KOHM-0603-1_10W-1%](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R2 4.7KOHM-0603-1_10W-1%](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_PASTE_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95e860&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/header/sparkfun/README.md) / [spar_95e860](../../navigation/functional_block/connector/i2c/header/sparkfun/spar_95e860/README.md) | J4 I2C_STANDARD (unmatched) |
| [B4 · I2C access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95e860&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [spar_95e860](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/spar_95e860/README.md) | J1 QWIIC_CONNECTORJS-1MM (unmatched) · J2 QWIIC_CONNECTORJS-1MM (unmatched) |
| [B5 · Auxiliary](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95e860&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [auxiliary](../../navigation/functional_block/connector/header/auxiliary/README.md) / [sparkfun](../../navigation/functional_block/connector/header/auxiliary/sparkfun/README.md) / [spar_95e860](../../navigation/functional_block/connector/header/auxiliary/sparkfun/spar_95e860/README.md) | J3 CONN_01 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 has a paste opening across two copper gaps. Pull-up assembly is unknown. U1 pads 2, 3, 4, 7 and 11 lack nets.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 31 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J4](oomp_normalized/presentation/functional_blocks.html#B3) | I2C breakout | Pins 1 to 4 carry GND, +3V3, SDA and SCL. U1 pins 6 and 5 share the bus with both Qwiic connectors. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B5) | Sensor interrupt | J3 pin 1 exposes the ~INT net from U1 pin 1. |
<!-- catalogue-blocks:end -->

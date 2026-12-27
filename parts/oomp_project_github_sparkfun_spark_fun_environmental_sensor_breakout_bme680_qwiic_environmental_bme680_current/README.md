# Hardware/Qwiic Environmental BME680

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

OOMP matched **10 of 13 eligible references (76.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 66 other references. The PCB contains 60 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R5 | 4 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J5 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| J7 | QWIIC | JST04_1MM_RA | JST SH match requires a compatible mating direction, signal pads and mounting tabs. |
| U1 | BME680 Air Quality Sensor | LGA3.0X3.0 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Environmental_Sensor_Breakout_BME680)

<!-- oomp:blocks:start -->
## Functional blocks

[Board pattern](../board_pattern_sensor_breakout_i2c_sparkfun/README.md) · [Interactive comparison](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/functional_blocks.html) · [Component details](oomp_normalized/presentation/functional_block_details.pdf)

[<img src="oomp_normalized/presentation/functional_blocks.png" width="680" alt="Functional block diagram">](oomp_normalized/presentation/functional_blocks.pdf)

U1 and both Qwiic sockets share 3.3 V. Two 4.7 kOhm resistors connect the bus to I2CPU0. Converted I2CPU0 and PWRLED0 show 0.00635 mm gaps at pad edges. Check original copper and fitted bridges.
<!-- oomp:blocks:end -->

<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1aca7) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/functional_blocks.html)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun BME680 modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Sensor](#sensor-blocks) | [Communication](#communication-blocks) | [Indicator](#indicator-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus access](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1aca7&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/qwiic/README.md) / [spar_16466](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/qwiic/spar_16466/README.md) | [J5 QWIIC](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) (candidate) · [J7 QWIIC](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) (candidate) · [J1 I2C](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B6 · SPI header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1aca7&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [auxiliary](../../navigation/functional_block/connector/header/auxiliary/README.md) / [sparkfun](../../navigation/functional_block/connector/header/auxiliary/sparkfun/README.md) / [qwiic](../../navigation/functional_block/connector/header/auxiliary/sparkfun/qwiic/README.md) / [spar_16466](../../navigation/functional_block/connector/header/auxiliary/sparkfun/qwiic/spar_16466/README.md) | [J2 SPI](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · BME680](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1aca7&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme680](../../navigation/functional_block/sensor/environmental/bme680/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/bme680/sparkfun/README.md) / [qwiic](../../navigation/functional_block/sensor/environmental/bme680/sparkfun/qwiic/README.md) / [spar_16466](../../navigation/functional_block/sensor/environmental/bme680/sparkfun/qwiic/spar_16466/README.md) | U1 BME680 Air Quality Sensor (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · CS and address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1aca7&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [handshake](../../navigation/functional_block/communication/handshake/README.md) / [cs_address](../../navigation/functional_block/communication/handshake/cs_address/README.md) / [sparkfun](../../navigation/functional_block/communication/handshake/cs_address/sparkfun/README.md) / [qwiic](../../navigation/functional_block/communication/handshake/cs_address/sparkfun/qwiic/README.md) / [spar_16466](../../navigation/functional_block/communication/handshake/cs_address/sparkfun/qwiic/spar_16466/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · ADDR0 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1aca7&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [qwiic](../../navigation/functional_block/communication/i2c/pullups/sparkfun/qwiic/README.md) / [spar_16466](../../navigation/functional_block/communication/i2c/pullups/sparkfun/qwiic/spar_16466/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2CPU0 I2C PU (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power light](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1aca7&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [qwiic](../../navigation/functional_block/indicator/status/power/sparkfun/qwiic/README.md) / [spar_16466](../../navigation/functional_block/indicator/status/power/sparkfun/qwiic/spar_16466/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R2 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWRLED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
<!-- square:end -->

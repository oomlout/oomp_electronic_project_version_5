# Hardware/CSS811_BME280_Breakout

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

OOMP matched **14 of 16 eligible references (87.5%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 28 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2, H4 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J3 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R13, R14 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R6 | 3 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U2 | CCS811 | LGA10 | No supported OOMP component family could be inferred. |
| U3 | BME280 | LGA-8-2.5X2.5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_BME280_CCS811_Combo)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a733a2) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_bme280_ccs811_combo_css811_bme280_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="SparkFun Qwiic CCS811 and BME280 modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Sensor](#sensor-blocks) | [Communication](#communication-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus ports](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a733a2&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [sparkfun](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/qwiic/README.md) / [spar_16466](../../navigation/functional_block/connector/i2c/qwiic/sparkfun/qwiic/spar_16466/README.md) | [J1 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J3 Qwiic Right Angle](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B7 · CCS811 options](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a733a2&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [auxiliary](../../navigation/functional_block/connector/header/auxiliary/README.md) / [sparkfun](../../navigation/functional_block/connector/header/auxiliary/sparkfun/README.md) / [spar_a733a2](../../navigation/functional_block/connector/header/auxiliary/sparkfun/spar_a733a2/README.md) | [J2 CCS811 Options](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · BME280](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a733a2&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bme280](../../navigation/functional_block/sensor/environmental/bme280/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/bme280/sparkfun/README.md) / [spar_a733a2](../../navigation/functional_block/sensor/environmental/bme280/sparkfun/spar_a733a2/README.md) | U3 BME280 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · CCS811](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a733a2&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [ccs811](../../navigation/functional_block/sensor/environmental/ccs811/README.md) / [sparkfun](../../navigation/functional_block/sensor/environmental/ccs811/sparkfun/README.md) / [spar_a733a2](../../navigation/functional_block/sensor/environmental/ccs811/sparkfun/spar_a733a2/README.md) | U2 CCS811 (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · BME280 address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a733a2&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [handshake](../../navigation/functional_block/communication/handshake/README.md) / [cs_address](../../navigation/functional_block/communication/handshake/cs_address/README.md) / [sparkfun](../../navigation/functional_block/communication/handshake/cs_address/sparkfun/README.md) / [spar_a733a2](../../navigation/functional_block/communication/handshake/cs_address/sparkfun/spar_a733a2/README.md) | ADR2 JUMPER-SMT_2_NO_SILK (unmatched) · [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a733a2&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [qwiic](../../navigation/functional_block/communication/i2c/pullups/sparkfun/qwiic/README.md) / [spar_16466](../../navigation/functional_block/communication/i2c/pullups/sparkfun/qwiic/spar_16466/README.md) | [R13 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R14 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP1 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |
| [B6 · CCS811 address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a733a2&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [handshake](../../navigation/functional_block/communication/handshake/README.md) / [cs_address](../../navigation/functional_block/communication/handshake/cs_address/README.md) / [sparkfun](../../navigation/functional_block/communication/handshake/cs_address/sparkfun/README.md) / [spar_a733a2](../../navigation/functional_block/communication/handshake/cs_address/sparkfun/spar_a733a2/README.md) | ADR1 JUMPER-SMT_2_NO_SILK (unmatched) · [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two sensors share SDA and SCL with three ports and one pair of 4.7 kOhm pull-ups.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 57 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify the two unmatched ICs and actual states of ADR1, ADR2 and JP1 before relying on the defaults.
<!-- catalogue-blocks:end -->

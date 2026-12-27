# Hardware/Photon-IMU-Shield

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

OOMP matched **12 of 14 eligible references (85.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | SPARK_PHOTONTEMPLATE_WIDE | SPARK_PHOTON_TEMPLATE_WIDE | No supported OOMP component family could be inferred. |
| U1 | LSM9DS1 | LGA24-8X4 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Photon_IMU_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_shield](../../navigation/board_pattern/sensor_shield/README.md) / [i2c](../../navigation/board_pattern/sensor_shield/i2c/README.md) / [sparkfun](../../navigation/board_pattern/sensor_shield/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Photon IMU Shield modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [sparkfun](../../navigation/functional_block/communication/i2c/pullups/sparkfun/README.md) / [spar_04c8a8](../../navigation/functional_block/communication/i2c/pullups/sparkfun/spar_04c8a8/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LSM9DS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lsm9ds1](../../navigation/functional_block/sensor/motion/lsm9ds1/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/lsm9ds1/sparkfun/README.md) / [spar_04c8a8](../../navigation/functional_block/sensor/motion/lsm9ds1/sparkfun/spar_04c8a8/README.md) | U1 LSM9DS1 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_04c8a8](../../navigation/functional_block/analog/capacitor/sparkfun/spar_04c8a8/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_04c8a8_b4](../../navigation/functional_block/analog/capacitor/sparkfun/spar_04c8a8_b4/README.md) | [C5 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_04c8a8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_04c8a8/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_04c8a8_b6](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_04c8a8_b6/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_04c8a8_b7](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_04c8a8_b7/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_04c8a8_b8](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_04c8a8_b8/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_04c8a8](../../navigation/functional_block/configuration/strap/sparkfun/spar_04c8a8/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_04c8a8_b10](../../navigation/functional_block/configuration/strap/sparkfun/spar_04c8a8_b10/README.md) | SJ4 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_04c8a8_b11](../../navigation/functional_block/configuration/strap/sparkfun/spar_04c8a8_b11/README.md) | SJ5 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_04c8a8_b12](../../navigation/functional_block/configuration/strap/sparkfun/spar_04c8a8_b12/README.md) | SJ6 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_04c8a8_b13](../../navigation/functional_block/configuration/strap/sparkfun/spar_04c8a8_b13/README.md) | SJ7 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B14 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_04c8a8_b14](../../navigation/functional_block/configuration/strap/sparkfun/spar_04c8a8_b14/README.md) | SJ8 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_04c8a8](../../navigation/functional_block/connector/header/sparkfun/spar_04c8a8/README.md) | [JP2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |
| [B16 · Photon](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [photon](../../navigation/functional_block/connector/host/photon/README.md) / [sparkfun](../../navigation/functional_block/connector/host/photon/sparkfun/README.md) / [spar_04c8a8](../../navigation/functional_block/connector/host/photon/sparkfun/spar_04c8a8/README.md) | JP1 SPARK_PHOTONTEMPLATE_WIDE (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

SJ7 and SJ8 can connect SPI clock and MOSI to the I²C lines. SJ1 and SJ4 select the magnetometer and IMU. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 117 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Control contacts | DEN_A/G, DRDY_M and interrupts reach U1. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B16) | Photon sensor buses | SCL, SDA and the SPI clock and data lines reach the module alongside SS and SS2. |
<!-- catalogue-blocks:end -->

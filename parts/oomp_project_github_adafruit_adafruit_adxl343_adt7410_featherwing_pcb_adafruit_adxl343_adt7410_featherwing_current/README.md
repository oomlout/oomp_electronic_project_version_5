# Adafruit ADXL343 ADT7410 Featherwing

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

OOMP matched **17 of 19 eligible references (89.5%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_16_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R7, R8, R9 | 9 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_sensor_accelerometer_lga_14_analog_devices_adxl343`](https://oom.lt/electronic_sensor_accelerometer_lga_14_analog_devices_adxl343) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| MS1 | FEATHERWING | FEATHERWING | No supported OOMP component family could be inferred. |
| U1 | ADT7410 | SOIC8_150MIL | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-ADXL343-ADT7410-Featherwing-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_adxl343_adt7410_featherwing_pcb_adafruit_adxl343_adt7410_featherwing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit ADXL343 ADT7410 Featherwing modules">](oomp_normalized/presentation/module_square.svg)

[Configuration](#configuration-blocks) | [Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Connector](#connector-blocks)

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · A0 select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_abc215](../../navigation/functional_block/configuration/address/adafruit/adaf_abc215/README.md) | SJ1 SOLDERJUMPER (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · A1 select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_abc215_b2](../../navigation/functional_block/configuration/address/adafruit/adaf_abc215_b2/README.md) | SJ2 SOLDERJUMPER (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · SDO select](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [adafruit](../../navigation/functional_block/configuration/address/adafruit/README.md) / [adaf_abc215_b3](../../navigation/functional_block/configuration/address/adafruit/adaf_abc215_b3/README.md) | SJ3 SOLDERJUMPER (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B7 · Output pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/output_pullup/adafruit/README.md) / [adaf_abc215](../../navigation/functional_block/configuration/output_pullup/adafruit/adaf_abc215/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Output pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/output_pullup/adafruit/README.md) / [adaf_abc215_b8](../../navigation/functional_block/configuration/output_pullup/adafruit/adaf_abc215_b8/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Output pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/output_pullup/adafruit/README.md) / [adaf_abc215_b9](../../navigation/functional_block/configuration/output_pullup/adafruit/adaf_abc215_b9/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Output pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/output_pullup/adafruit/README.md) / [adaf_abc215_b10](../../navigation/functional_block/configuration/output_pullup/adafruit/adaf_abc215_b10/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [adafruit](../../navigation/functional_block/communication/i2c/pullups/adafruit/README.md) / [adaf_abc215](../../navigation/functional_block/communication/i2c/pullups/adafruit/adaf_abc215/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · ADT7410](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [adt7410](../../navigation/functional_block/sensor/environmental/adt7410/README.md) / [adafruit](../../navigation/functional_block/sensor/environmental/adt7410/adafruit/README.md) / [adaf_abc215](../../navigation/functional_block/sensor/environmental/adt7410/adafruit/adaf_abc215/README.md) | U1 ADT7410 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · ADXL343](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [adxl343](../../navigation/functional_block/sensor/motion/adxl343/README.md) / [adafruit](../../navigation/functional_block/sensor/motion/adxl343/adafruit/README.md) / [adaf_abc215](../../navigation/functional_block/sensor/motion/adxl343/adafruit/adaf_abc215/README.md) | [U2 ADXL343](https://oom.lt/electronic_sensor_accelerometer_lga_14_analog_devices_adxl343) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Feather bus](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_abc215](../../navigation/functional_block/connector/header/adafruit/adaf_abc215/README.md) | [JP2 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B12 · Feather I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_abc215_b12](../../navigation/functional_block/connector/header/adafruit/adaf_abc215_b12/README.md) | [JP3 HEADER-1X16_76MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |
| [B13 · Thermal alerts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_abc215_b13](../../navigation/functional_block/connector/header/adafruit/adaf_abc215_b13/README.md) | [JP1 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Motion alerts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_abc215_b14](../../navigation/functional_block/connector/header/adafruit/adaf_abc215_b14/README.md) | [JP4 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B15 · Feather](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [adafruit](../../navigation/functional_block/connector/header/feather/adafruit/README.md) / [adaf_abc215](../../navigation/functional_block/connector/header/feather/adafruit/adaf_abc215/README.md) | MS1 FEATHERWING (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ADT7410 has CT and INT. ADXL343 has INT1 and INT2. CS is high and SDO selects address. Both devices use SCL and SDA.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 112 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Feather bus | SCL, SDA and GPIO contacts share MS1 alongside EN and USB. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B12) | Feather I/O | SPI, RX, TX and analog contacts pass directly to MS1 along with reset and power. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Thermal alerts | CT and INT from U1 have pull-ups R3 and R4. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B14) | Motion alerts | INT1 and INT2 from U2 have pull-ups R7 and R9. |
| [MS1](oomp_normalized/presentation/functional_blocks.html#B15) | Feather host | I²C reaches both sensors. SPI and serial signals pass through JP3. |
<!-- catalogue-blocks:end -->

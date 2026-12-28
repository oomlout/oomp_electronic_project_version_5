# Adafruit BNO055 and BMP280 BFF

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

OOMP matched **14 of 17 eligible references (82.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 55 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R7 | 5 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | BMP280 | BMP280 | No supported OOMP component family could be inferred. |
| U$5 | IC1 | BNO055 | No supported OOMP component family could be inferred. |
| X1 | 32.768 KHz | XTAL3215 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-BNO055-BMP280-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [adafruit](../../navigation/board_pattern/sensor_breakout/i2c/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit BNO055 and BMP280 BFF modules">](oomp_normalized/presentation/module_square.svg)

[Communication](#communication-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Clock](#clock-blocks) | [Connector](#connector-blocks)

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Bus pull-ups](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0079](../functional_block_communication_i2c_pullups/example/example_0079/README.md) | [R1 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · BMP280](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bmp280](../../navigation/functional_block/sensor/environmental/bmp280/README.md) / [example_0005](../functional_block_sensor_environmental_bmp280/example/example_0005/README.md) | U1 BMP280 (unmatched) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B3 · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [bno055](../../navigation/functional_block/sensor/motion/bno055/README.md) / [example_0003](../functional_block_sensor_motion_bno055/example/example_0003/README.md) | U$5 IC1 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0545](../functional_block_analog_capacitor/example/example_0545/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0546](../functional_block_analog_capacitor/example/example_0546/README.md) | [C1 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0547](../functional_block_analog_capacitor/example/example_0547/README.md) | [C2 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0659](../functional_block_analog_rail_bias/example/example_0659/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0662](../functional_block_analog_rail_bias/example/example_0662/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0660](../functional_block_analog_rail_bias/example/example_0660/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0661](../functional_block_analog_rail_bias/example/example_0661/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0032](../functional_block_configuration_address_bias/example/example_0032/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0385](../functional_block_configuration_strap/example/example_0385/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B14 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0060](../functional_block_configuration_address/example/example_0060/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B15 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0127](../functional_block_configuration_address/example/example_0127/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B16 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0128](../functional_block_configuration_address/example/example_0128/README.md) | SJ4 SOLDERJUMPER (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Crystal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0062](../functional_block_clock_crystal/example/example_0062/README.md) | X1 32.768 KHz (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1204](../functional_block_connector_header/example/example_1204/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B18 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1205](../functional_block_connector_header/example/example_1205/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 91 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

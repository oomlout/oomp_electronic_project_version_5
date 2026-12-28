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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [i2c](../../navigation/board_pattern/sensor_breakout/i2c/README.md) / [example_0221](../board_pattern_sensor_breakout_i2c/example/example_0221/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit ADXL343 ADT7410 Featherwing modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0686/README.md) |
| [Form factor](../form_factor/README.md) | [FeatherWing](../form_factor_feather_wing/example/example_0029/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0097/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0317/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0621/README.md) |

[Address](#circuit-1) | [Pullups · I²C](#circuit-2) | [Environmental sensor](#circuit-3) | [Motion sensor](#circuit-4) | [Output pullup](#circuit-5) | [GPIO header](#circuit-6) | [Data only header](#circuit-7) | [GPIO header](#circuit-8)

<a name="circuit-1"></a>
### Address · 3 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Address · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0079](../functional_block_configuration_address/example/example_0079/README.md) | SJ1 SOLDERJUMPER (unmatched) · [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Address · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0080](../functional_block_configuration_address/example/example_0080/README.md) | SJ2 SOLDERJUMPER (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Address · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0081](../functional_block_configuration_address/example/example_0081/README.md) | SJ3 SOLDERJUMPER (unmatched) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-2"></a>
### Pullups · I²C · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0054](../functional_block_communication_i2c_pullups/example/example_0054/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-3"></a>
### Environmental sensor · U1 · ADT7410

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [adt7410](../../navigation/functional_block/sensor/environmental/adt7410/README.md) / [example_0003](../functional_block_sensor_environmental_adt7410/example/example_0003/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND | U1 ADT7410 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Motion sensor · U2 · ADXL343

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Motion sensor · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [adxl343](../../navigation/functional_block/sensor/motion/adxl343/README.md) / [example_0004](../functional_block_sensor_motion_adxl343/example/example_0004/README.md) | [U2 ADXL343](https://oom.lt/electronic_sensor_accelerometer_lga_14_analog_devices_adxl343) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Output pullup · 4 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Output pullup · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [example_0002](../functional_block_configuration_output_pullup/example/example_0002/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Output pullup · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [example_0004](../functional_block_configuration_output_pullup/example/example_0004/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Output pullup · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [example_0005](../functional_block_configuration_output_pullup/example/example_0005/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Output pullup · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [output_pullup](../../navigation/functional_block/configuration/output_pullup/README.md) / [example_0003](../functional_block_configuration_output_pullup/example/example_0003/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### GPIO header · 12 pads · 2.54 mm · 16 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0872](../functional_block_connector_header/example/example_0872/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP2 HEADER-1X1276MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B12 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0873](../functional_block_connector_header/example/example_0873/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [JP3 HEADER-1X16_76MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_16_pin) |

<a name="circuit-7"></a>
### Data only header · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0874](../functional_block_connector_header/example/example_0874/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B14 · Data only header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0875](../functional_block_connector_header/example/example_0875/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP4 HEADER-1X2ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-8"></a>
### GPIO header · MS1 · 30 pads

| Circuit and taxonomy | Components |
|---|---|
| [B15 · GPIO header · MS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc215&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [feather](../../navigation/functional_block/connector/header/feather/README.md) / [example_0016](../functional_block_connector_header_feather/example/example_0016/README.md)<br>MS1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | MS1 FEATHERWING (unmatched) |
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

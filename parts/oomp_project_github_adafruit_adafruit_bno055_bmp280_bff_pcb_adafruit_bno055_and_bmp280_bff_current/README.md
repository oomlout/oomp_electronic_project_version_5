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

OOMP matched **15 of 17 eligible references (88.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 55 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable.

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
| U1 | 1 | [`electronic_ic_sensor_barometric_pressure_lga_8_bosch_sensortec_bmp280`](https://oom.lt/electronic_ic_sensor_barometric_pressure_lga_8_bosch_sensortec_bmp280) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U$5 | IC1 | BNO055 | No supported OOMP component family could be inferred. |
| X1 | 32.768 KHz | XTAL3215 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-BNO055-BMP280-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_bno055_bmp280_bff_pcb_adafruit_bno055_and_bmp280_bff_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [example_0011](../board_pattern_sensor/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit BNO055 and BMP280 BFF modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0962/README.md) · [SPI](../interface_digital_spi/example/example_0416/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0150/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0450/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0857/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0338/README.md) |

[Pullups · I²C](#circuit-1) | [Environmental sensor](#circuit-2) | [Motion sensor](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Address bias](#circuit-6) | [Crystal](#circuit-7) | [Strap](#circuit-8) | [Address](#circuit-9) | [Header](#circuit-10)

<a name="circuit-1"></a>
### Pullups · I²C · R1 · 2.2K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0079](../functional_block_communication_i2c_pullups/example/example_0079/README.md) | [R1 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) · [R2 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-2"></a>
### Environmental sensor · U1 · BMP280

The sensor measures environmental conditions and makes the readings available to the host.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Environmental sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [environmental](../../navigation/functional_block/sensor/environmental/README.md) / [bmp280](../../navigation/functional_block/sensor/environmental/bmp280/README.md) / [example_0005](../functional_block_sensor_environmental_bmp280/example/example_0005/README.md)<br>↳ Local bypass · C5 10uF · 3.3V to GND | [U1 BMP280](https://oom.lt/electronic_ic_sensor_barometric_pressure_lga_8_bosch_sensortec_bmp280) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Motion sensor · U$5 · IC1

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Motion sensor · U$5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [bno055](../../navigation/functional_block/sensor/motion/bno055/README.md) / [example_0003](../functional_block_sensor_motion_bno055/example/example_0003/README.md) | U$5 IC1 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### Capacitor · 2 × 22pF · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0545](../functional_block_analog_capacitor/example/example_0545/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0546](../functional_block_analog_capacitor/example/example_0546/README.md) | [C1 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |
| [B6 · Capacitor · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0547](../functional_block_analog_capacitor/example/example_0547/README.md) | [C2 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-5"></a>
### Rail bias · 4 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0659](../functional_block_analog_rail_bias/example/example_0659/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B9 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0662](../functional_block_analog_rail_bias/example/example_0662/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B10 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0660](../functional_block_analog_rail_bias/example/example_0660/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B11 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0661](../functional_block_analog_rail_bias/example/example_0661/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Address bias · R4 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0032](../functional_block_configuration_address_bias/example/example_0032/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Crystal · X1 · 32.768 KHz

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Crystal · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0062](../functional_block_clock_crystal/example/example_0062/README.md) | X1 32.768 KHz (unmatched) |

<a name="circuit-8"></a>
### Strap · SJ1 · SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0385](../functional_block_configuration_strap/example/example_0385/README.md) | SJ1 SOLDERJUMPER (unmatched) |

<a name="circuit-9"></a>
### Address · 3 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Address · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0060](../functional_block_configuration_address/example/example_0060/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B15 · Address · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0127](../functional_block_configuration_address/example/example_0127/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B16 · Address · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0128](../functional_block_configuration_address/example/example_0128/README.md) | SJ4 SOLDERJUMPER (unmatched) |

<a name="circuit-10"></a>
### Header · 2 × HEADER-1X7_CASTEL

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1204](../functional_block_connector_header/example/example_1204/README.md) | [JP1 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B18 · Header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f03a49&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1205](../functional_block_connector_header/example/example_1205/README.md) | [JP3 HEADER-1X7_CASTEL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 91 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

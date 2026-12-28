# Hardware/SparkFun-SX1509-Breakout

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **15 of 20 eligible references (75.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 33 other references. The PCB contains 33 footprints. The last render placed 11 component models. Check model coverage for JP4, U1, JP3, SJ6, SJ8. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4, R5, R6 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| STANDOFF1, STANDOFF2, STANDOFF3, STANDOFF4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP3 | M10X2ROUND_NOSILK | 2X10_ROUND_NOSILK | No supported OOMP component family could be inferred. |
| JP4 | M10X2ROUND_NOSILK | 2X10_ROUND_NOSILK | No supported OOMP component family could be inferred. |
| SJ6 | A-VCC1 | PAD-JUMPER-2-NO_NO_SILK | No supported OOMP component family could be inferred. |
| SJ8 | B-VCC2 | PAD-JUMPER-2-NO_NO_SILK | No supported OOMP component family could be inferred. |
| U1 | SX1509 | QFN-28 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SX1509_IO-Expander)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_sx1509_io_expander_spark_fun_sx1509_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [i2c](../../navigation/board_pattern/interface/i2c/README.md) / [example_0006](../board_pattern_interface_i2c/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun SX1509 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0274/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0040/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0122/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0242/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0089/README.md) |

[Io expander](#circuit-1) | [Pullups · I²C](#circuit-2) | [Rail bias](#circuit-3) | [Address](#circuit-4) | [Supply select](#circuit-5) | [I²C header](#circuit-6) | [GPIO header](#circuit-7) | [Reset bias](#circuit-8)

<a name="circuit-1"></a>
### Io expander · U1 · SX1509

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Io expander · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [io_expander](../../navigation/functional_block/communication/io_expander/README.md) / [sx1509](../../navigation/functional_block/communication/io_expander/sx1509/README.md) / [example_0001](../functional_block_communication_io_expander_sx1509/example/example_0001/README.md)<br>↳ Local bypass · C2 0.1uF · VCC1 to GND<br>↳ Local bypass · C3 0.1uF · VCC2 to GND | U1 SX1509 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Pullups · I²C · R2 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0171](../functional_block_communication_i2c_pullups/example/example_0171/README.md) | [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R4 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · SJ1 JUMPER-PAD-3-NC_BY_TRACE (unmatched) |

<a name="circuit-3"></a>
### Rail bias · 3 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1192](../functional_block_analog_rail_bias/example/example_1192/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1193](../functional_block_analog_rail_bias/example/example_1193/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1194](../functional_block_analog_rail_bias/example/example_1194/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Address · 2 × JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0175](../functional_block_configuration_address/example/example_0175/README.md) | SJ4 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B7 · Address · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0176](../functional_block_configuration_address/example/example_0176/README.md) | SJ5 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |

<a name="circuit-5"></a>
### Supply select · 2 × GND · A-VCC1 + 3 more

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Supply select · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0016](../functional_block_configuration_supply_select/example/example_0016/README.md) | SJ6 A-VCC1 (unmatched) |
| [B9 · Supply select · SJ8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0021](../functional_block_configuration_supply_select/example/example_0021/README.md) | SJ8 B-VCC2 (unmatched) |
| [B10 · Supply select · SJ7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0017](../functional_block_configuration_supply_select/example/example_0017/README.md) | SJ7 GND (unmatched) |
| [B11 · Supply select · SJ9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0018](../functional_block_configuration_supply_select/example/example_0018/README.md) | SJ9 GND (unmatched) |
| [B12 · Supply select · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0019](../functional_block_configuration_supply_select/example/example_0019/README.md) | SJ2 VCC1-3.3V (unmatched) |
| [B13 · Supply select · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [supply_select](../../navigation/functional_block/configuration/supply_select/README.md) / [example_0020](../functional_block_configuration_supply_select/example/example_0020/README.md) | SJ3 VCC2-3.3V (unmatched) |

<a name="circuit-6"></a>
### I²C header · 2 × 6 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · I²C header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1727](../functional_block_connector_header/example/example_1727/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP1 M06SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B15 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1728](../functional_block_connector_header/example/example_1728/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 M06SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-7"></a>
### GPIO header · 2 × 2 × 10 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B16 · GPIO header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [gpio](../../navigation/functional_block/connector/header/gpio/README.md) / [example_0001](../functional_block_connector_header_gpio/example/example_0001/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP3 M10X2ROUND_NOSILK (unmatched) |
| [B17 · GPIO header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [gpio](../../navigation/functional_block/connector/header/gpio/README.md) / [example_0002](../functional_block_connector_header_gpio/example/example_0002/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP4 M10X2ROUND_NOSILK (unmatched) |

<a name="circuit-8"></a>
### Reset bias · R3 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Reset bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4153c5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0103](../functional_block_programming_reset_bias/example/example_0103/README.md) | [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Check SJ6/SJ7 and SJ8/SJ9 before use. Each pair can connect a header bus to a bank supply or ground. SJ2 and SJ3 feed bank rails.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 120 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B14) | I/O controller | SCL and SDA reach U1 alongside INT and RESET. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B15) | Clock access | SCL and SDA reach U1 alongside OSCIO and RESET. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B16) | Bank 1 | Ports 0 to 7 reach U1. Check supply and ground jumper selections. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B17) | Bank 2 | Ports 8 to 15 reach U1. Check supply and ground jumper selections. |
<!-- catalogue-blocks:end -->

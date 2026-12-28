# Hardware/BBB_Breakout_Cape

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

OOMP matched **17 of 20 eligible references (85.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5 | 5 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3, U$4, U$5 | 4 | [`electronic_connector_header_2_54_mm_pitch_through_hole_23_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| SJ1 | I2C EN | SMT-JUMPER_3_2-NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| U1 | EEPROM-I2CSMD | SO08 | No supported OOMP component family could be inferred. |
| U$1 | BEAGLE_BONE_BLACK_CAPE | BEAGLE_BONE_BLACK_CAPE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/BeagleBone_Black_Proto_Cape)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_beagle_bone_black_proto_cape_bbb_breakout_cape_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [prototype_shield](../../navigation/board_pattern/prototype_shield/README.md) / [example_0006](../board_pattern_prototype_shield/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="BBB Breakout Cape modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0947/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0148/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0445/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0769/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0853/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0848/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pullups · I²C](#circuit-1) | [Activity](#circuit-2) | [Rail bias](#circuit-3) | [Address](#circuit-4) | [Strap](#circuit-5) | [GPIO header](#circuit-6) | [Indicator contacts header](#circuit-7) | [GPIO header](#circuit-8) | [Eeprom](#circuit-9)

<a name="circuit-1"></a>
### Pullups · I²C · R4 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0328](../functional_block_communication_i2c_pullups/example/example_0328/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ1 I2C EN (unmatched) |

<a name="circuit-2"></a>
### Activity · 2 × RED

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0925](../functional_block_indicator_activity/example/example_0925/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B3 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0926](../functional_block_indicator_activity/example/example_0926/README.md) | [D2 RED](https://oom.lt/electronic_led_0603_red) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Rail bias · 3 × 4.7k · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2015](../functional_block_analog_rail_bias/example/example_2015/README.md) | [R6 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2016](../functional_block_analog_rail_bias/example/example_2016/README.md) | [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B6 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2017](../functional_block_analog_rail_bias/example/example_2017/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B7 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_2018](../functional_block_analog_rail_bias/example/example_2018/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-4"></a>
### Address · A0 · A1

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0262](../functional_block_configuration_address/example/example_0262/README.md) | SJ4 A0 (unmatched) |
| [B9 · Address · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0263](../functional_block_configuration_address/example/example_0263/README.md) | SJ3 A1 (unmatched) |

<a name="circuit-5"></a>
### Strap · SJ5 · WP

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1059](../functional_block_configuration_strap/example/example_1059/README.md) | SJ5 WP (unmatched) |

<a name="circuit-6"></a>
### GPIO header · U$1 · 92 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · GPIO header · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [beaglebone](../../navigation/functional_block/connector/beaglebone/README.md) / [example_0002](../functional_block_connector_beaglebone/example/example_0002/README.md)<br>U$1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | U$1 BEAGLE_BONE_BLACK_CAPE (unmatched) |

<a name="circuit-7"></a>
### Indicator contacts header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Indicator contacts header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2869](../functional_block_connector_header/example/example_2869/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Indicator contacts header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2870](../functional_block_connector_header/example/example_2870/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) | [JP2 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### GPIO header · 4 × 23 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B14 · GPIO header · U$2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2871](../functional_block_connector_header/example/example_2871/README.md)<br>U$2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [U$2 M23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |
| [B15 · GPIO header · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2872](../functional_block_connector_header/example/example_2872/README.md)<br>U$3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [U$3 M23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |
| [B16 · GPIO header · U$4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2873](../functional_block_connector_header/example/example_2873/README.md)<br>U$4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [U$4 M23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |
| [B17 · GPIO header · U$5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2874](../functional_block_connector_header/example/example_2874/README.md)<br>U$5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | [U$5 M23](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_23_pin) |

<a name="circuit-9"></a>
### Eeprom · U1 · EEPROM-I2CSMD

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Eeprom · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0022](../functional_block_memory_eeprom/example/example_0022/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 1.74 mm) | U1 EEPROM-I2CSMD (unmatched) |
| [B19 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee108f&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1169](../functional_block_power_supply_bypass/example/example_1169/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 uses the cape I²C pair. SJ3/4 change A1 and A0. SJ5 can raise WP against R6.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 225 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$1](oomp_normalized/presentation/functional_blocks.html#B11) | BeagleBone cape rows | P8 and P9 carry GPIO, AIN0 to AIN6, SCL, SDA and supply connections. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Indicator contacts | JP1 reaches R7 and JP2 reaches R8 in the indicator branches. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B13) | Indicator contacts | JP1 reaches R7 and JP2 reaches R8 in the indicator branches. |
| [U$2](oomp_normalized/presentation/functional_blocks.html#B14) | Host breakout | BeagleBone cape contacts pass through to matching rows. |
| [U$3](oomp_normalized/presentation/functional_blocks.html#B15) | Host breakout | BeagleBone cape contacts pass through to matching rows. |
| [U$4](oomp_normalized/presentation/functional_blocks.html#B16) | Host breakout | Cape rows split SCL and SDA across the two headers with 3.3V and 5V supplies. |
| [U$5](oomp_normalized/presentation/functional_blocks.html#B17) | Host breakout | Cape rows split SCL and SDA across the two headers with 3.3V and 5V supplies. |
<!-- catalogue-blocks:end -->

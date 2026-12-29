# Hardware/Qwiic EEPROM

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

OOMP matched **17 of 18 eligible references (94.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 64 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J4 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP4, JP7, JP8 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R6, R7 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | CAT24C51 | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Qwiic_EEPROM_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_qwiic_eeprom_breakout_qwiic_eeprom_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [storage](../../navigation/board_pattern/storage/README.md) / [eeprom](../../navigation/board_pattern/storage/eeprom/README.md) / [example_0002](../board_pattern_storage_eeprom/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Qwiic EEPROM modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0542/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0129/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0250/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0434/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0483/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0489/README.md) |

**Still to verify** · U1 value CAT24C51 conflicts with RM24C512C symbol. Verify memory device.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Write protect](#circuit-1) | [I²C · JST](#circuit-2) | [Pullups · I²C](#circuit-3) | [Indicator](#circuit-4) | [Rail bias](#circuit-5) | [Address](#circuit-6) | [Data only header](#circuit-7) | [Eeprom](#circuit-8)

<a name="circuit-1"></a>
### Write protect · WP0 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Write protect · WP0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [write_protect](../../navigation/functional_block/configuration/write_protect/README.md) / [example_0002](../functional_block_configuration_write_protect/example/example_0002/README.md) | WP0 JUMPER-SMT_2_NO_SILK (unmatched) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-2"></a>
### I²C · JST · J2 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I²C · JST · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0118](../functional_block_connector_i2c_qwiic/example/example_0118/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J2 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 QWIIC_RA](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J5 CONN_041X04_NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-3"></a>
### Pullups · I²C · R4 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0234](../functional_block_communication_i2c_pullups/example/example_0234/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · I2C0 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-4"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0274](../functional_block_indicator_status_power/example/example_0274/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · POWER0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Rail bias · 3 × 100k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1526](../functional_block_analog_rail_bias/example/example_1526/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B6 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1527](../functional_block_analog_rail_bias/example/example_1527/README.md) | [R6 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B7 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1528](../functional_block_analog_rail_bias/example/example_1528/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-6"></a>
### Address · 3 × JUMPER-SMT_3_1-NC_TRACE_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address · E0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0205](../functional_block_configuration_address/example/example_0205/README.md) | E0 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B9 · Address · E1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0207](../functional_block_configuration_address/example/example_0207/README.md) | E1 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B10 · Address · E2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0206](../functional_block_configuration_address/example/example_0206/README.md) | E2 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

<a name="circuit-7"></a>
### Data only header · J1 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Data only header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2229](../functional_block_connector_header/example/example_2229/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J1 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-8"></a>
### Eeprom · U1 · CAT24C51

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Eeprom · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0011](../functional_block_memory_eeprom/example/example_0011/README.md)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND (inferred, 3.00 mm) | U1 CAT24C51 (unmatched) |
| [B13 · Local bypass for U1 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=868e97&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1212](../functional_block_power_supply_bypass/example/example_1212/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

E0 through E2 have individual selection links. R1 biases WP low. WP0 can raise WP.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 55 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

U1 value CAT24C51 conflicts with RM24C512C symbol. Verify memory device.
<!-- catalogue-blocks:end -->

# Hardware/ZX_Gesture_Sensor_SMD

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

OOMP matched **28 of 34 eligible references (82.4%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 48 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C5, C8 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6 | 2 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R5, R7 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R9, R13, R14 | 5 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8 | 2 | [`electronic_resistor_0603_1_ohm`](https://oom.lt/electronic_resistor_0603_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| STANDOFF1, STANDOFF2 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_amplifier_single_operational_sot_23_5_microchip_technology_mcp6021t_e_ot`](https://oom.lt/electronic_ic_amplifier_single_operational_sot_23_5_microchip_technology_mcp6021t_e_ot) | Catalogue order code or supplier number, footprint and pad count agree. | awaiting render |
| U3, U4 | 2 | [`electronic_transistor_sot_26_mosfet_complementary_pair_enhancement_mode_20_volt_diodes_incorporated_dmc2700udm_7`](https://oom.lt/electronic_transistor_sot_26_mosfet_complementary_pair_enhancement_mode_20_volt_diodes_incorporated_dmc2700udm_7) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | SFH4641SHORT2 | SFH4641-SHORT2 | Component family was inferred, but package size was not. |
| D2 | SFH4641SHORT2 | SFH4641-SHORT2 | Component family was inferred, but package size was not. |
| Q1 | MMBT2222A | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-NCHANNEL2N7002PW | SOT323 | Component family was inferred, but package size was not. |
| U1 | PIC16F1823-14PINTSSOP | TSSOP14 | No supported OOMP component family could be inferred. |
| U5 | TSSP57038 | TSOP572 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ZX_Gesture_Sensor_SMD)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_zx_gesture_sensor_smd_zx_gesture_sensor_smd_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [optical](../../navigation/board_pattern/sensor/optical/README.md) / [gesture](../../navigation/board_pattern/sensor/optical/gesture/README.md) / [example_0005](../board_pattern_sensor_optical_gesture/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ZX Gesture Sensor SMD modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0713/README.md) · [UART](../interface_digital_uart/example/example_0374/README.md) |
| [Component role](../component_role/README.md) | [Address strap](../component_role_communication_i2c_address_strap/example/example_0106/README.md) · [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0335/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0653/README.md) |

**Still to verify** · Resolve controller, optical receiver and drive stages.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Pullups · I²C](#circuit-1) | [Amplifier](#circuit-2) | [Capacitor](#circuit-3) | [Diode](#circuit-4) | [Rail bias](#circuit-5) | [Address bias](#circuit-6) | [Resistor](#circuit-7) | [Transistor](#circuit-8) | [Address](#circuit-9) | [I²C header](#circuit-10) | [UART header](#circuit-11) | [VCC rail bypass](#circuit-12) | [Test contacts](#circuit-13) | [Device](#circuit-14)

<a name="circuit-1"></a>
### Pullups · I²C · R10 · 4.7K

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pullups · I²C · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0271](../functional_block_communication_i2c_pullups/example/example_0271/README.md) | [R10 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R11 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · SJ1 JUMPER-PAD-3-NC_BY_PASTE (unmatched) |

<a name="circuit-2"></a>
### Amplifier · U2 · MCP6021T-E/OT

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Amplifier · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [amplifier](../../navigation/functional_block/analog/amplifier/README.md) / [example_0030](../functional_block_analog_amplifier/example/example_0030/README.md) | [U2 MCP6021T-E/OT](https://oom.lt/electronic_ic_amplifier_single_operational_sot_23_5_microchip_technology_mcp6021t_e_ot) |

<a name="circuit-3"></a>
### Capacitor · 2 × 10nF

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1454](../functional_block_analog_capacitor/example/example_1454/README.md) | [C4 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B4 · Capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1455](../functional_block_analog_capacitor/example/example_1455/README.md) | [C6 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |

<a name="circuit-4"></a>
### Diode · 2 × SFH4641SHORT2

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0512](../functional_block_analog_diode/example/example_0512/README.md) | D1 SFH4641SHORT2 (unmatched) |
| [B6 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [diode](../../navigation/functional_block/analog/diode/README.md) / [example_0513](../functional_block_analog_diode/example/example_0513/README.md) | D2 SFH4641SHORT2 (unmatched) |

<a name="circuit-5"></a>
### Rail bias · 3 × 100k · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1701](../functional_block_analog_rail_bias/example/example_1701/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B8 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1703](../functional_block_analog_rail_bias/example/example_1703/README.md) | [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Rail bias · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1704](../functional_block_analog_rail_bias/example/example_1704/README.md) | [R7 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B11 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1702](../functional_block_analog_rail_bias/example/example_1702/README.md) | [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Address bias · R12 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Address bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0079](../functional_block_configuration_address_bias/example/example_0079/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-7"></a>
### Resistor · 3 × 1K · 2 × 1 + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Resistor · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1018](../functional_block_analog_resistor/example/example_1018/README.md) | [R6 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B13 · Resistor · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1019](../functional_block_analog_resistor/example/example_1019/README.md) | [R8 1](https://oom.lt/electronic_resistor_0603_1_ohm) |
| [B14 · Resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1020](../functional_block_analog_resistor/example/example_1020/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B15 · Resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1021](../functional_block_analog_resistor/example/example_1021/README.md) | [R13 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B16 · Resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1022](../functional_block_analog_resistor/example/example_1022/README.md) | [R14 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B17 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1023](../functional_block_analog_resistor/example/example_1023/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B18 · Resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_1024](../functional_block_analog_resistor/example/example_1024/README.md) | [R3 1K 1%](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-8"></a>
### Transistor · MMBT2222A · MOSFET-NCHANNEL2N7002PW

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0281](../functional_block_analog_transistor/example/example_0281/README.md) | Q1 MMBT2222A (unmatched) |
| [B20 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0282](../functional_block_analog_transistor/example/example_0282/README.md) | Q2 MOSFET-NCHANNEL2N7002PW (unmatched) |

<a name="circuit-9"></a>
### Address · SJ2 · JUMPER-PAD-2-NOYES_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Address · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0230](../functional_block_configuration_address/example/example_0230/README.md) | SJ2 JUMPER-PAD-2-NOYES_SILK (unmatched) |

<a name="circuit-10"></a>
### I²C header · JP2 · 5 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · I²C header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2505](../functional_block_connector_header/example/example_2505/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [JP2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-11"></a>
### UART header · JP1 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · UART header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2506](../functional_block_connector_header/example/example_2506/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP1 M06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-12"></a>
### VCC rail bypass · 4 × 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1265](../functional_block_power_supply_bypass/example/example_1265/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B25 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1266](../functional_block_power_supply_bypass/example/example_1266/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B26 · VCC rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1267](../functional_block_power_supply_bypass/example/example_1267/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B27 · VCC rail bypass · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1268](../functional_block_power_supply_bypass/example/example_1268/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-13"></a>
### Test contacts · 5 × TEST-POINT3X4

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0912](../functional_block_test_contact/example/example_0912/README.md) | TP1 TEST-POINT3X4 (unmatched) |
| [B30 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0913](../functional_block_test_contact/example/example_0913/README.md) | TP2 TEST-POINT3X4 (unmatched) |
| [B31 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0914](../functional_block_test_contact/example/example_0914/README.md) | TP3 TEST-POINT3X4 (unmatched) |
| [B32 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0915](../functional_block_test_contact/example/example_0915/README.md) | TP4 TEST-POINT3X4 (unmatched) |
| [B33 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0916](../functional_block_test_contact/example/example_0916/README.md) | TP5 TEST-POINT3X4 (unmatched) |

<a name="circuit-14"></a>
### Device · 2 × DMC2700UDM · PIC16F1823-14PINTSSOP + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B34 · Device · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0130](../functional_block_unresolved_device/example/example_0130/README.md) | [U3 DMC2700UDM](https://oom.lt/electronic_transistor_sot_26_mosfet_complementary_pair_enhancement_mode_20_volt_diodes_incorporated_dmc2700udm_7) |
| [B35 · Device · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0131](../functional_block_unresolved_device/example/example_0131/README.md) | [U4 DMC2700UDM](https://oom.lt/electronic_transistor_sot_26_mosfet_complementary_pair_enhancement_mode_20_volt_diodes_incorporated_dmc2700udm_7) |
| [B36 · Device · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0132](../functional_block_unresolved_device/example/example_0132/README.md)<br>↳ Local bypass · C7 4.7uF · VCC to GND (inferred, 3.44 mm) | U1 PIC16F1823-14PINTSSOP (unmatched) |
| [B28 · Local bypass for U1 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1269](../functional_block_power_supply_bypass/example/example_1269/README.md) | [C7 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |
| [B37 · Device · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b1b4a6&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [unresolved](../../navigation/functional_block/unresolved/README.md) / [device](../../navigation/functional_block/unresolved/device/README.md) / [example_0133](../functional_block_unresolved_device/example/example_0133/README.md) | U5 TSSP57038 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 108 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Resolve controller, optical receiver and drive stages.
<!-- catalogue-blocks:end -->

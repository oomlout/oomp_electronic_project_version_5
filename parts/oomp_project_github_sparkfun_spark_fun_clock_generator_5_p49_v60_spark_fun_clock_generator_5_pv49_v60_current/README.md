# Hardware/SparkFun_Clock_Generator_5PV49V60

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_clock_generator_5_p49_v60_spark_fun_clock_generator_5_pv49_v60_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **24 of 27 eligible references (88.9%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 67 other references. The PCB contains 78 footprints. The last render placed 22 component models. Check model coverage for U1, Y1, FB1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7 | 7 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C12 | 2 | [`electronic_capacitor_0402_12_pico_farad`](https://oom.lt/electronic_capacitor_0402_12_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J1, J2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) | Right-angle Qwiic footprint matches four JST SH contacts and both mounting tabs. | placed |
| J3, J5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| J7, J8 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| R1, R2, R5 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_2_2_ohm`](https://oom.lt/electronic_resistor_0603_2_2_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | FERRITE_BEAD-120_OHM-0402 | 0402 | The component value could not be normalized into an OOMP ID. |
| U1 | IDT_5P49V60_CLOCK_GENERATOR | VFQFPN-24 | No supported OOMP component family could be inferred. |
| Y1 | 16MHz | CRYSTAL-SMD-2X2.5MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Clock_Generator_5P49V60)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_clock_generator_5_p49_v60_spark_fun_clock_generator_5_pv49_v60_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [clock](../../navigation/board_pattern/clock/README.md) / [generator](../../navigation/board_pattern/clock/generator/README.md) / [example_0001](../board_pattern_clock_generator/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Clock Generator 5 PV49 V60 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0387/README.md) |
| [Connector standard](../connector_standard/README.md) | [Qwiic](../connector_standard_i2c_qwiic/example/example_0094/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0179/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0299/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0335/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0346/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal network](#circuit-1) | [I²C · JST](#circuit-2) | [Pullups · I²C](#circuit-3) | [Indicator](#circuit-4) | [Rail bias](#circuit-5) | [Resistor](#circuit-6) | [Generator](#circuit-7) | [Strap](#circuit-8) | [Data only header](#circuit-9) | [Data only header](#circuit-10) | [Return only header](#circuit-11) | [Ferrite](#circuit-12)

<a name="circuit-1"></a>
### Crystal network · Y1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal network · Y1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal_network](../../navigation/functional_block/clock/crystal_network/README.md) / [example_0019](../functional_block_clock_crystal_network/example/example_0019/README.md) | Y1 16MHz (unmatched) · [C10 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) · [C12 12pF](https://oom.lt/electronic_capacitor_0402_12_pico_farad) |

<a name="circuit-2"></a>
### I²C · JST · J1 · 4 pads · 1 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · I²C · JST · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [qwiic](../../navigation/functional_block/connector/i2c/qwiic/README.md) / [example_0090](../functional_block_connector_i2c_qwiic/example/example_0090/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [jst](../../navigation/functional_block/connector/i2c/jst/README.md) / [1_mm](../../navigation/functional_block/connector/i2c/jst/1_mm/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J1 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J2 QWIIC_RIGHT_ANGLE](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_4_pin_jst_sm04b_srss_tb) · [J4 CONN_05NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-3"></a>
### Pullups · I²C · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pullups · I²C · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0194](../functional_block_communication_i2c_pullups/example/example_0194/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · JP1 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-4"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0231](../functional_block_indicator_status_power/example/example_0231/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1KOHM-0402-1/16W-1%](https://oom.lt/electronic_resistor_0402_1000_ohm) · LED0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Rail bias · R5 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1307](../functional_block_analog_rail_bias/example/example_1307/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-6"></a>
### Resistor · R4 · 2.2

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0764](../functional_block_analog_resistor/example/example_0764/README.md) | [R4 2.2](https://oom.lt/electronic_resistor_0603_2_2_ohm) |

<a name="circuit-7"></a>
### Generator · U1 · IDT_5P49V60_CLOCK_GENERATOR

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Generator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [generator](../../navigation/functional_block/clock/generator/README.md) / [5p49v60](../../navigation/functional_block/clock/generator/5p49v60/README.md) / [example_0001](../functional_block_clock_generator_5p49v60/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · 3.3V to GND (inferred, 2.34 mm)<br>↳ Local bypass · C2 0.1uF · 3.3V to GND (inferred, 2.65 mm)<br>↳ Local bypass · C3 0.1uF · 3.3V to GND (inferred, 1.91 mm)<br>↳ Local bypass · C4 0.1uF · 3.3V to GND (inferred, 1.93 mm)<br>↳ Local bypass · C5 0.1uF · 3.3V to GND (inferred, 2.00 mm)<br>↳ Local bypass · C6 0.1uF · 3.3V to GND (inferred, 1.94 mm)<br>↳ Local bypass · C7 0.1uF · 3.3V to GND (inferred, 2.15 mm)<br>↳ Local bypass · C8 1.0uF · 3.3V to GND (inferred, 2.92 mm)<br>↳ Local bypass · C9 10uF · 3.3V to GND (inferred, 2.13 mm) | U1 IDT_5P49V60_CLOCK_GENERATOR (unmatched) |
| [B13 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1106](../functional_block_power_supply_bypass/example/example_1106/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Local bypass for U1 (inferred) · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1106](../functional_block_power_supply_bypass/example/example_1106/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B15 · Local bypass for U1 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1106](../functional_block_power_supply_bypass/example/example_1106/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Local bypass for U1 (inferred) · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1106](../functional_block_power_supply_bypass/example/example_1106/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B17 · Local bypass for U1 (inferred) · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1106](../functional_block_power_supply_bypass/example/example_1106/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B18 · Local bypass for U1 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1106](../functional_block_power_supply_bypass/example/example_1106/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B19 · Local bypass for U1 (inferred) · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1106](../functional_block_power_supply_bypass/example/example_1106/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B20 · Local bypass for U1 (inferred) · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1107](../functional_block_power_supply_bypass/example/example_1107/README.md) | [C8 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B21 · Local bypass for U1 (inferred) · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1020](../functional_block_power_supply_bypass/example/example_1020/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-8"></a>
### Strap · JP2 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Strap · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0682](../functional_block_configuration_strap/example/example_0682/README.md) | JP2 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-9"></a>
### Data only header · 2 × 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Data only header · J7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1962](../functional_block_connector_header/example/example_1962/README.md)<br>J7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J7 CONN_01PTH_NO_SILK_SMALL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B10 · Data only header · J8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1963](../functional_block_connector_header/example/example_1963/README.md)<br>J8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | [J8 CONN_01PTH_NO_SILK_SMALL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-10"></a>
### Data only header · J3 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Data only header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1964](../functional_block_connector_header/example/example_1964/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J3 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-11"></a>
### Return only header · J5 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Return only header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1965](../functional_block_connector_header/example/example_1965/README.md)<br>J5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | [J5 CONN_08NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-12"></a>
### Ferrite · FB1 · FERRITE_BEAD-120_OHM-0402

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d777c&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0136](../functional_block_power_supply_ferrite/example/example_0136/README.md) | FB1 FERRITE_BEAD-120_OHM-0402 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J7 and J8 carry CLKINB and CLKIN. J3 exposes four output pairs. R4 and FB1 each have both ends on 3.3V. No distinct filtered rail is established.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 103 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

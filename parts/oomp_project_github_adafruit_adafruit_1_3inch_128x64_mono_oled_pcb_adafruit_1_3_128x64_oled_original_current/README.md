# Adafruit_1.3_128x64_OLED_Original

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

OOMP matched **27 of 29 eligible references (93.1%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 26 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C6, C7, C8 | 5 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2, D3 | 3 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1, Q2 | 2 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R5, R6, R11, R12, R13, R14 | 8 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_390000_ohm`](https://oom.lt/electronic_resistor_0805_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$23, U$24, U$25, U$26 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | UG-2864HSWEG01 | UG-2864HSWEG01_1.3_WRAPAROUND | Component family was inferred, but package size was not. |
| U2 | VREG_SOT23-5 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-1.3inch-128x64-Mono-OLED-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_1_3inch_128x64_mono_oled_pcb_adafruit_1_3_128x64_oled_original_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [spi_i2c](../../navigation/board_pattern/display_breakout/spi_i2c/README.md) / [example_0003](../board_pattern_display_breakout_spi_i2c/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 1.3 128x64 OLED Original modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0309/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0330/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0398/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0645/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0429/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0560/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0250/README.md) |

[Panel](#circuit-1) | [Mode](#circuit-2) | [Bus channel](#circuit-3) | [Linear regulator](#circuit-4) | [Rail bias](#circuit-5) | [Address bias](#circuit-6) | [Strap](#circuit-7) | [Power and data header](#circuit-8) | [Diode](#circuit-9) | [3.3V rail bypass](#circuit-10)

<a name="circuit-1"></a>
### Panel · U1 · UG-2864HSWEG01

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0013](../functional_block_display_panel_oled/example/example_0013/README.md)<br>↳ Local bypass · C5 10uF · Net-(C5-P$2) to GND | U1 UG-2864HSWEG01 (unmatched) · [C3 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C4 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C8 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [R3 390K](https://oom.lt/electronic_resistor_0805_390000_ohm) |

<a name="circuit-2"></a>
### Mode · SJ2 · SOLDERJUMPERREFLOW_NOPASTE

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Mode · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0029](../functional_block_configuration_mode/example/example_0029/README.md) | SJ2 SOLDERJUMPERREFLOW_NOPASTE (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-3"></a>
### Bus channel · 2 × BSS138

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus channel · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0009](../functional_block_level_translation_mosfet_bus_channel/example/example_0009/README.md) | [Q1 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R11 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R13 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B4 · Bus channel · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [bus_channel](../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) / [example_0010](../functional_block_level_translation_mosfet_bus_channel/example/example_0010/README.md) | [Q2 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · [R12 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R14 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-4"></a>
### Linear regulator · U2 · VREG_SOT23-5

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0020](../functional_block_power_supply_linear_regulator/example/example_0020/README.md)<br>↳ Input bypass · C1 10uF · VIN to GND<br>↳ Output bypass · C2 10uF · 3.3V to GND | U2 VREG_SOT23-5 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### Rail bias · 2 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0167](../functional_block_analog_rail_bias/example/example_0167/README.md) | [R4 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B7 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0166](../functional_block_analog_rail_bias/example/example_0166/README.md) | [R5 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-6"></a>
### Address bias · R6 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Address bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address_bias](../../navigation/functional_block/configuration/address_bias/README.md) / [example_0007](../functional_block_configuration_address_bias/example/example_0007/README.md) | [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-7"></a>
### Strap · SJ1 · SOLDERJUMPERREFLOW_NOPASTE

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0303](../functional_block_configuration_strap/example/example_0303/README.md) | SJ1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

<a name="circuit-8"></a>
### Power and data header · JP1 · 8 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0308](../functional_block_connector_header/example/example_0308/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X870MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |

<a name="circuit-9"></a>
### Diode · 3 × 1N4148

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [example_0014](../functional_block_level_translation_diode/example/example_0014/README.md) | [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B12 · Diode · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [example_0015](../functional_block_level_translation_diode/example/example_0015/README.md) | [D2 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |
| [B13 · Diode · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [diode](../../navigation/functional_block/level_translation/diode/README.md) / [example_0016](../functional_block_level_translation_diode/example/example_0016/README.md) | [D3 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

<a name="circuit-10"></a>
### 3.3V rail bypass · 2 × 2.2uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0628](../functional_block_power_supply_bypass/example/example_0628/README.md) | [C6 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
| [B15 · 3.3V rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af6edc&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0628](../functional_block_power_supply_bypass/example/example_0628/README.md) | [C7 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 has separate C1 and C2 pump pairs. Q1 and Q2 shift data and clock. The drawing calls for SJ2 for I²C. Check SJ1 at D2 and BS1 before use.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 93 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B10) | Selectable OLED bus | D0 clock and D1 data pass Q2 and Q1. CS, reset and DC/SA0 use diodes. I²C depends on SJ2 and the SJ1 data link. |
<!-- catalogue-blocks:end -->

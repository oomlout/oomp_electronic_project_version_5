# Hardware/1.81_Grayscale_OLED_Breakout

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

OOMP matched **18 of 21 eligible references (85.7%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C8 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C10, C11 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2 | 1 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_5600_ohm`](https://oom.lt/electronic_resistor_0603_5600_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_boost_converter_adjustable_sot_23_5_diodes_incorporated_ap3012ktr_g1`](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_23_5_diodes_incorporated_ap3012ktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d`](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| DS1 | OEL_1.8OEL_Y3B | OEL_1.8_FPC_Y3B | Component family was inferred, but package size was not. |
| L1 | 10uH | INDUCTOR_4.7UH | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Flexible_Grayscale_OLED)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [oled](../../navigation/board_pattern/display/oled/README.md) / [example_0015](../board_pattern_display_oled/example/example_0015/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="1.81 Grayscale OLED Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0365/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0387/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0510/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Switching converter](#circuit-1) | [Panel](#circuit-2) | [Linear regulator](#circuit-3) | [Capacitor](#circuit-4) | [SPI header](#circuit-5) | [Txb0104](#circuit-6) | [3.3V rail bypass](#circuit-7) | [VIN rail bypass](#circuit-8) | [Test contacts](#circuit-9)

<a name="circuit-1"></a>
### Switching converter · U1 · AP3012

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [example_0014](../functional_block_power_supply_switching_converter_boost/example/example_0014/README.md)<br>↳ Input bypass · C1 1.0uF · VIN to GND (inferred, 2.79 mm) | [U1 AP3012](https://oom.lt/electronic_ic_power_management_boost_converter_adjustable_sot_23_5_diodes_incorporated_ap3012ktr_g1) · L1 10uH (unmatched) · D1 1A/23V/620mV (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 0.1uF/25V](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 2.2uF/25V](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [R1 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R2 5.6k](https://oom.lt/electronic_resistor_0603_5600_ohm) |
| [B9 · Local bypass for U1 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1243](../functional_block_power_supply_bypass/example/example_1243/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Panel · DS1 · OEL_1.8OEL_Y3B

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Panel · DS1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0027](../functional_block_display_panel_oled/example/example_0027/README.md) | DS1 OEL_1.8OEL_Y3B (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Linear regulator · U2 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0087](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0087/README.md)<br>↳ Input bypass · C8 1.0uF · VIN to GND<br>↳ Output bypass · C9 2.2uF · 3.3V to GND | [U2 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C9 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · C7 · 2.2uF/25V

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1425](../functional_block_analog_capacitor/example/example_1425/README.md) | [C7 2.2uF/25V](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |

<a name="circuit-5"></a>
### SPI header · J2 · 6 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · SPI header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2454](../functional_block_connector_header/example/example_2454/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [J2 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

<a name="circuit-6"></a>
### Txb0104 · U3 · TXB0104

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Txb0104 · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [example_0007](../functional_block_level_translation_integrated_txb0104/example/example_0007/README.md) | [U3 TXB0104](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d) |

<a name="circuit-7"></a>
### 3.3V rail bypass · 0.1uF · 1.0uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · 3.3V rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B10 · 3.3V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### VIN rail bypass · C11 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · VIN rail bypass · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1242](../functional_block_power_supply_bypass/example/example_1242/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-9"></a>
### Test contacts · 7 × TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0879](../functional_block_test_contact/example/example_0879/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B12 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0880](../functional_block_test_contact/example/example_0880/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B13 · Test contacts · TP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0881](../functional_block_test_contact/example/example_0881/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B14 · Test contacts · TP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0882](../functional_block_test_contact/example/example_0882/README.md) | TP4 TEST-POINT3 (unmatched) |
| [B15 · Test contacts · TP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0883](../functional_block_test_contact/example/example_0883/README.md) | TP5 TEST-POINT3 (unmatched) |
| [B16 · Test contacts · TP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1117](../functional_block_test_contact/example/example_1117/README.md) | TP6 TEST-POINT3 (unmatched) |
| [B17 · Test contacts · TP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0884](../functional_block_test_contact/example/example_0884/README.md) | TP7 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 translates SCLK, SDIN, CS and RES. DS1 has 3.3V and 12V rails. C7 and TP5 share VCOMH. The higher rail comes from U1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 77 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B5) | OLED serial control | SCLK_HIGH and SDIN_HIGH pass U3 together with CS and RES. VIN feeds U1 and U2. |
<!-- catalogue-blocks:end -->

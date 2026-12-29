# Adafruit NeoPXL8 Friend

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

OOMP matched **9 of 13 eligible references (69.2%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IC3 | 1 | [`electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1`](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin`](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) | Four isolated resistor pairs, eight SMD pad positions, package and resistance agree. | awaiting render |
| U$3, U$7 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | RJ45_V_UNSH | RJ45_VERTICAL_UNSHIELDED | Component family was inferred, but package size was not. |
| CN2 | RJ45_V_UNSH | RJ45_VERTICAL_UNSHIELDED | Component family was inferred, but package size was not. |
| NEO_OUT2 | HEADER-2X8 | 2X08 | No supported OOMP component family could be inferred. |
| U1 | 74HCT245 | TSSOP20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPXL8-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03d93b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pxl8_pcbs_adafruit_neo_pxl8_friend_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [level_shifter](../../navigation/board_pattern/lighting/level_shifter/README.md) / [example_0001](../board_pattern_lighting_level_shifter/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Neo PXL8 Friend modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0012/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0015/README.md) |

[Charge pump](#circuit-1) | [Buffer](#circuit-2) | [Power and data header](#circuit-3) | [Data only header](#circuit-4) | [Modular](#circuit-5)

<a name="circuit-1"></a>
### Charge pump · IC3 · AP3602

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Charge pump · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03d93b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [ap3602](../../navigation/functional_block/power_supply/charge_pump/ap3602/README.md) / [example_0001](../functional_block_power_supply_charge_pump_ap3602/example/example_0001/README.md)<br>↳ Input bypass · C2 1uF · 3.3V to GND | [IC3 AP3602](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) · [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Buffer · U1 · 74HCT245

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Buffer · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03d93b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74hct245](../../navigation/functional_block/communication/buffer/74hct245/README.md) / [example_0001](../functional_block_communication_buffer_74hct245/example/example_0001/README.md) | U1 74HCT245 (unmatched) · [R1 100](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) · [R2 100](https://oom.lt/electronic_resistor_array_4_x_0603_convex_100_ohm_8_pin) |

<a name="circuit-3"></a>
### Power and data header · JP1 · 10 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03d93b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0020](../functional_block_connector_header/example/example_0020/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X1070MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-4"></a>
### Data only header · NEO_OUT2 · 2 × 8 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Data only header · NEO_OUT2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03d93b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0021](../functional_block_connector_header/example/example_0021/README.md)<br>NEO_OUT2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | NEO_OUT2 HEADER-2X8 (unmatched) |

<a name="circuit-5"></a>
### Modular · 2 × RJ45_V_UNSH

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Modular · CN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03d93b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0001](../functional_block_connector_modular/example/example_0001/README.md) | CN1 RJ45_V_UNSH (unmatched) |
| [B6 · Modular · CN2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03d93b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0002](../functional_block_connector_modular/example/example_0002/README.md) | CN2 RJ45_V_UNSH (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 T/R is high and OE is grounded. R1 and R2 are 100 ohm series packs. CN2 takes channels 0 to 3 and CN1 takes 4 to 7.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 90 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B3) | Pixel inputs | Pins 8 down to 1 feed U1 channels 0 through 7. Pins 9 and 10 supply GND and 3.3V. |
| [NEO_OUT2](oomp_normalized/presentation/functional_blocks.html#B4) | Pixel outputs | Even pins 16 down to 2 share buffered channels 0 through 7 with CN2 and CN1. Odd pins return ground. |
<!-- catalogue-blocks:end -->

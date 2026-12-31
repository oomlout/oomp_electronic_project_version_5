# Adafruit 2.7in Sharp Memory Display

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **19 of 22 eligible references (86.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 27 footprints. The last render placed 13 component models. Check model coverage for IC2, U1, FB2, FB1, IC1. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C8 | 3 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C5, C6, C7 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC2 | 1 | [`electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1`](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_9_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653`](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$21, U$22, U$27, U$28 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | FERRITE | _0805 | The component value could not be normalized into an OOMP ID. |
| FB2 | FERRITE | _0805 | The component value could not be normalized into an OOMP ID. |
| IC1 | LS013B4DN04 | SHARP_2.7IN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **59 DRC violations** (4 errors and 55 warnings) and **13 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-Sharp-Memory-Display-PCBs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_2_7in_sharp_memory_display_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [memory_lcd](../../navigation/board_pattern/display/memory_lcd/README.md) / [example_0002](../board_pattern_display_memory_lcd/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 2.7in Sharp Memory Display modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0286/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0453/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0299/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0387/README.md) |

[74hc4050](#circuit-1) | [Charge pump](#circuit-2) | [Panel](#circuit-3) | [Linear regulator](#circuit-4) | [SPI header](#circuit-5) | [Ferrite](#circuit-6)

<a name="circuit-1"></a>
### 74hc4050 · U1 · 74HC4050D

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 74hc4050 · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [example_0020](../functional_block_level_translation_integrated_74hc4050/example/example_0020/README.md) | [U1 74HC4050D](https://oom.lt/electronic_ic_logic_hex_buffer_level_shifter_soic_16_nexperia_74hc4050d_653) · [R1 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R3 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C1 0.1µF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Charge pump · IC2 · AP3602

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Charge pump · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0009](../functional_block_power_supply_charge_pump/example/example_0009/README.md)<br>↳ Input bypass · C7 10uF · VIN to GND | [IC2 AP3602](https://oom.lt/electronic_ic_power_management_charge_pump_regulated_converter_sot_23_6_diodes_incorporated_ap3602aktr_g1) · [C8 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-3"></a>
### Panel · IC1 · LS013B4DN04

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Panel · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0023](../functional_block_display_panel/example/example_0023/README.md)<br>↳ Local bypass · C2 1µF · AVDD to AGND<br>↳ Local bypass · C3 1µF · 5.0V to GND | IC1 LS013B4DN04 (unmatched) · [C2 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C3 1µF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

<a name="circuit-4"></a>
### Linear regulator · U2 · AP2112K-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0034](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0034/README.md)<br>↳ Input bypass · C4 10µF · VIN to GND<br>↳ Output bypass · C5 10µF · 3.3V to GND | [U2 AP2112K-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C4 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-5"></a>
### SPI header · JP1 · 9 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · SPI header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0611](../functional_block_connector_header/example/example_0611/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP1 HEADER-1X970MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_9_pin) |

<a name="circuit-6"></a>
### Ferrite · 2 × FERRITE

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Ferrite · FB1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0049](../functional_block_power_supply_ferrite/example/example_0049/README.md) | FB1 FERRITE (unmatched) |
| [B7 · Ferrite · FB2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7b6d64&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0050](../functional_block_power_supply_ferrite/example/example_0050/README.md) | FB2 FERRITE (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

LS013B4DN04 label on 2.7in lands. AP3602 supplies 5.0V. FB1 feeds AVDD from 5.0V, FB2 links AGND and GND. Panel variant and logic limits unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 70 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B5) | Memory LCD serial | SCLK, SI and SCS feed U1 along with EXTMODE, DISP and EXTCOMIN. U1 uses 3.3V despite _5V labels. |
<!-- catalogue-blocks:end -->

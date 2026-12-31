# Hardware/SparkFun_TLC5940_Breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **41 of 45 eligible references (91.1%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 54 other references. The PCB contains 51 footprints. The last render placed 38 component models. Check model coverage for U3, U2, C2, C1. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj`](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2, JP3, JP4, JP5, JP6, JP7, JP8, JP9, JP10, JP11, JP12, JP13, JP14, JP15, JP16 | 16 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP17, JP18 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| JP19, JP20 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP22, JP23 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17, R18, R19 | 17 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 10uF | EIA3528 | Component family was inferred, but package size was not. |
| R20 | R2 | AXIAL-0.3-KIT | Component family was inferred, but package size was not. |
| U2 | V_REG_MIC52055V | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | TLC5940-RHB | QFN-32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LED_Driver_Breakout-TLC5940)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [led_driver](../../navigation/board_pattern/lighting/led_driver/README.md) / [example_0002](../board_pattern_lighting_led_driver/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun TLC5940 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0311/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0331/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0430/README.md) |

[Led driver](#circuit-1) | [Linear regulator](#circuit-2) | [Mode](#circuit-3) | [Pullup](#circuit-4) | [Power and data header](#circuit-5) | [Data only header](#circuit-6) | [LED channel 0 header](#circuit-7) | [5V rail bypass](#circuit-8)

<a name="circuit-1"></a>
### Led driver · U3 · TLC5940-RHB

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Led driver · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [tlc5940](../../navigation/functional_block/lighting/led_driver/tlc5940/README.md) / [example_0001](../functional_block_lighting_led_driver_tlc5940/example/example_0001/README.md) | U3 TLC5940-RHB (unmatched) · [R19 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) · R20 R2 (unmatched) |

<a name="circuit-2"></a>
### Linear regulator · U2 · V_REG_MIC52055V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0014](../functional_block_power_supply_linear_regulator_mic5205/example/example_0014/README.md)<br>↳ Input bypass · C2 10uF · VCC to GND<br>↳ Output bypass · C1 10uF · 5V to GND | U2 V_REG_MIC52055V (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt_avx_taja106k016rnj) · C2 10uF (unmatched) |

<a name="circuit-3"></a>
### Mode · SJ2 · SOLDERJUMPERTRACE

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Mode · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0054](../functional_block_configuration_mode/example/example_0054/README.md) | SJ2 SOLDERJUMPERTRACE (unmatched) |

<a name="circuit-4"></a>
### Pullup · 16 × 2.2k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullup · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0033](../functional_block_configuration_pullup/example/example_0033/README.md) | [R10 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B5 · Pullup · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0044](../functional_block_configuration_pullup/example/example_0044/README.md) | [R11 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B6 · Pullup · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0045](../functional_block_configuration_pullup/example/example_0045/README.md) | [R12 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B7 · Pullup · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0046](../functional_block_configuration_pullup/example/example_0046/README.md) | [R13 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B8 · Pullup · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0047](../functional_block_configuration_pullup/example/example_0047/README.md) | [R14 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B9 · Pullup · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0048](../functional_block_configuration_pullup/example/example_0048/README.md) | [R15 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B10 · Pullup · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0034](../functional_block_configuration_pullup/example/example_0034/README.md) | [R16 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B11 · Pullup · R17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0035](../functional_block_configuration_pullup/example/example_0035/README.md) | [R17 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B12 · Pullup · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0036](../functional_block_configuration_pullup/example/example_0036/README.md) | [R18 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B13 · Pullup · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0037](../functional_block_configuration_pullup/example/example_0037/README.md) | [R3 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B14 · Pullup · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0038](../functional_block_configuration_pullup/example/example_0038/README.md) | [R4 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B15 · Pullup · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0039](../functional_block_configuration_pullup/example/example_0039/README.md) | [R5 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B16 · Pullup · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0040](../functional_block_configuration_pullup/example/example_0040/README.md) | [R6 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B17 · Pullup · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0041](../functional_block_configuration_pullup/example/example_0041/README.md) | [R7 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B18 · Pullup · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0042](../functional_block_configuration_pullup/example/example_0042/README.md) | [R8 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |
| [B19 · Pullup · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0043](../functional_block_configuration_pullup/example/example_0043/README.md) | [R9 2.2k](https://oom.lt/electronic_resistor_0603_2200_ohm) |

<a name="circuit-5"></a>
### Power and data header · 2 × 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Power and data header · JP22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2264](../functional_block_connector_header/example/example_2264/README.md)<br>JP22 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP22 INPUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B39 · Power and data header · JP23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2282](../functional_block_connector_header/example/example_2282/README.md)<br>JP23 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP23 OUTPUT](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-6"></a>
### Data only header · 2 × 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Data only header · JP19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2265](../functional_block_connector_header/example/example_2265/README.md)<br>JP19 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP19 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B22 · Data only header · JP20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2265](../functional_block_connector_header/example/example_2265/README.md)<br>JP20 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP20 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-7"></a>
### LED channel 0 header · 16 × 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B23 · LED channel 0 header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2266](../functional_block_connector_header/example/example_2266/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP1 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B24 · LED channel 6 header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2267](../functional_block_connector_header/example/example_2267/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP10 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B25 · LED channel 10 header · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2268](../functional_block_connector_header/example/example_2268/README.md)<br>JP11 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP11 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B26 · LED channel 14 header · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2269](../functional_block_connector_header/example/example_2269/README.md)<br>JP12 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP12 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B27 · LED channel 3 header · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2270](../functional_block_connector_header/example/example_2270/README.md)<br>JP13 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP13 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B28 · LED channel 7 header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2271](../functional_block_connector_header/example/example_2271/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP14 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B29 · LED channel 11 header · JP15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2272](../functional_block_connector_header/example/example_2272/README.md)<br>JP15 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP15 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B30 · LED channel 15 header · JP16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2273](../functional_block_connector_header/example/example_2273/README.md)<br>JP16 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP16 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B31 · LED channel 4 header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2274](../functional_block_connector_header/example/example_2274/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP2 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B32 · LED channel 8 header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2275](../functional_block_connector_header/example/example_2275/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B33 · LED channel 12 header · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2276](../functional_block_connector_header/example/example_2276/README.md)<br>JP4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP4 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B34 · LED channel 1 header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2277](../functional_block_connector_header/example/example_2277/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP5 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B35 · LED channel 5 header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2278](../functional_block_connector_header/example/example_2278/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP6 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B36 · LED channel 9 header · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2279](../functional_block_connector_header/example/example_2279/README.md)<br>JP7 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP7 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B37 · LED channel 13 header · JP8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2280](../functional_block_connector_header/example/example_2280/README.md)<br>JP8 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP8 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B38 · LED channel 2 header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2281](../functional_block_connector_header/example/example_2281/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP9 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-8"></a>
### 5V rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B40 · 5V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1170](../functional_block_power_supply_bypass/example/example_1170/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 logic uses 5V from U2. OUT0 through OUT15 have individual resistors to VCC. R19 and R20 parallel IREF to ground. R20 value reads R2, so verify assembly.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

40 blocks · 143 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP22](oomp_normalized/presentation/functional_blocks.html#B20) | Shift data input | SIN reaches U3 with SCLK, GSCLK, XLAT and BLANK. The row includes VCC and GND. |
| [JP19](oomp_normalized/presentation/functional_blocks.html#B21) | Driver mode and fault | VPRG reaches U3 and SJ2. XERR reaches U3 pin 22. |
| [JP20](oomp_normalized/presentation/functional_blocks.html#B22) | Driver mode and fault | VPRG reaches U3 and SJ2. XERR reaches U3 pin 22. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B23) | LED channel 0 | U3 OUT0 reaches R3 to VCC. Header also carries VCC and GND. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B24) | LED channel 6 | U3 OUT6 reaches R9 to VCC. Header also carries VCC and GND. |
| [JP11](oomp_normalized/presentation/functional_blocks.html#B25) | LED channel 10 | U3 OUT10 reaches R13 to VCC. Header also carries VCC and GND. |
| [JP12](oomp_normalized/presentation/functional_blocks.html#B26) | LED channel 14 | U3 OUT14 reaches R17 to VCC. Header also carries VCC and GND. |
| [JP13](oomp_normalized/presentation/functional_blocks.html#B27) | LED channel 3 | U3 OUT3 reaches R6 to VCC. Header also carries VCC and GND. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | LED channel 7 | U3 OUT7 reaches R10 to VCC. Header also carries VCC and GND. |
| [JP15](oomp_normalized/presentation/functional_blocks.html#B29) | LED channel 11 | U3 OUT11 reaches R14 to VCC. Header also carries VCC and GND. |
| [JP16](oomp_normalized/presentation/functional_blocks.html#B30) | LED channel 15 | U3 OUT15 reaches R18 to VCC. Header also carries VCC and GND. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B31) | LED channel 4 | U3 OUT4 reaches R7 to VCC. Header also carries VCC and GND. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B32) | LED channel 8 | U3 OUT8 reaches R11 to VCC. Header also carries VCC and GND. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B33) | LED channel 12 | U3 OUT12 reaches R15 to VCC. Header also carries VCC and GND. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B34) | LED channel 1 | U3 OUT1 reaches R4 to VCC. Header also carries VCC and GND. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B35) | LED channel 5 | U3 OUT5 reaches R8 to VCC. Header also carries VCC and GND. |
| [JP7](oomp_normalized/presentation/functional_blocks.html#B36) | LED channel 9 | U3 OUT9 reaches R12 to VCC. Header also carries VCC and GND. |
| [JP8](oomp_normalized/presentation/functional_blocks.html#B37) | LED channel 13 | U3 OUT13 reaches R16 to VCC. Header also carries VCC and GND. |
| [JP9](oomp_normalized/presentation/functional_blocks.html#B38) | LED channel 2 | U3 OUT2 reaches R5 to VCC. Header also carries VCC and GND. |
| [JP23](oomp_normalized/presentation/functional_blocks.html#B39) | Shift data output | SOUT reaches U3 with SCLK, GSCLK, XLAT and BLANK. The row includes VCC and GND. |
<!-- catalogue-blocks:end -->

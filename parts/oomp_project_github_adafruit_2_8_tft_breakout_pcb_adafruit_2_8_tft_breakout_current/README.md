# Adafruit 2.8 TFT Breakout v2

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_2_8_tft_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_2_8_tft_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 30 eligible references (80.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 38 footprints. The last render placed 19 component models. Check model coverage for IC1, IC3, IC2, X1, Q1, IC4, U$10. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C5 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_10_ohm`](https://oom.lt/electronic_resistor_0805_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R7 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R8, R9, R10, R11, R12 | 6 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$7, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC2 | 74LVC245 | SO20W | No supported OOMP component family could be inferred. |
| IC3 | 74LVC245 | SO20W | No supported OOMP component family could be inferred. |
| IC4 | APX803-SAG | SOT23 | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| U$10 | DISP_LCD_1.28IN_240X320_50PIN | TFT_2.83IN_240X320_50PIN | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **167 DRC violations** (49 errors and 118 warnings) and **32 unconnected items**. 7 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/2.8-TFT-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_2_8_tft_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [tft](../../navigation/board_pattern/display/tft/README.md) / [example_0043](../board_pattern_display_tft/example/example_0043/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 2.8 TFT Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0548/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0593/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0773/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0346/README.md) |

[Reset](#circuit-1) | [Backlight](#circuit-2) | [Panel](#circuit-3) | [Series resistor](#circuit-4) | [Linear regulator](#circuit-5) | [Mode](#circuit-6) | [Pulldown](#circuit-7) | [Power and data header](#circuit-8) | [SPI header](#circuit-9) | [74lvc245](#circuit-10) | [Removable](#circuit-11) | [VCC rail bypass](#circuit-12) | [+5V rail bypass](#circuit-13)

<a name="circuit-1"></a>
### Reset · IC4 · APX803-SAG

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0092](../functional_block_programming_reset/example/example_0092/README.md) | IC4 APX803-SAG (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Backlight · Q1 · MMBT2222

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0039](../functional_block_drive_backlight/example/example_0039/README.md) | Q1 MMBT2222 (unmatched) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R7 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-3"></a>
### Panel · U$10 · DISP_LCD_1.28IN_240X320_50PIN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Panel · U$10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [example_0049](../functional_block_display_panel/example/example_0049/README.md) | U$10 DISP_LCD_1.28IN_240X320_50PIN (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-4"></a>
### Series resistor · 4 × 10

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Series resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0025](../functional_block_drive_series_resistor/example/example_0025/README.md) | [R1 10](https://oom.lt/electronic_resistor_0805_10_ohm) |
| [B5 · Series resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0026](../functional_block_drive_series_resistor/example/example_0026/README.md) | [R2 10](https://oom.lt/electronic_resistor_0805_10_ohm) |
| [B6 · Series resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0027](../functional_block_drive_series_resistor/example/example_0027/README.md) | [R3 10](https://oom.lt/electronic_resistor_0805_10_ohm) |
| [B7 · Series resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0028](../functional_block_drive_series_resistor/example/example_0028/README.md) | [R4 10](https://oom.lt/electronic_resistor_0805_10_ohm) |

<a name="circuit-5"></a>
### Linear regulator · IC1 · MIC5225-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Linear regulator · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [example_0027](../functional_block_power_supply_linear_regulator_mic5225/example/example_0027/README.md)<br>↳ Input bypass · C5 10uF · +5V to GND<br>↳ Output bypass · C3 10uF · VCC to GND | [IC1 MIC5225-3.3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_microchip_mic5225_3_3ym5_tr) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Mode · 4 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Mode · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0037](../functional_block_configuration_mode/example/example_0037/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B10 · Mode · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0038](../functional_block_configuration_mode/example/example_0038/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B11 · Mode · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0039](../functional_block_configuration_mode/example/example_0039/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B12 · Mode · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0040](../functional_block_configuration_mode/example/example_0040/README.md) | SJ4 SOLDERJUMPER (unmatched) |

<a name="circuit-7"></a>
### Pulldown · 5 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Pulldown · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0008](../functional_block_configuration_pulldown/example/example_0008/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B14 · Pulldown · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0009](../functional_block_configuration_pulldown/example/example_0009/README.md) | [R11 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B15 · Pulldown · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0010](../functional_block_configuration_pulldown/example/example_0010/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B16 · Pulldown · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0011](../functional_block_configuration_pulldown/example/example_0011/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B17 · Pulldown · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0012](../functional_block_configuration_pulldown/example/example_0012/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-8"></a>
### Power and data header · JP1 · 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1217](../functional_block_connector_header/example/example_1217/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X20ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-9"></a>
### SPI header · JP2 · 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · SPI header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1218](../functional_block_connector_header/example/example_1218/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP2 HEADER-1X20ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-10"></a>
### 74lvc245 · 2 × 74LVC245

| Circuit and taxonomy | Components |
|---|---|
| [B20 · 74lvc245 · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [example_0010](../functional_block_level_translation_integrated_74lvc245/example/example_0010/README.md) | IC2 74LVC245 (unmatched) |
| [B21 · 74lvc245 · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [example_0011](../functional_block_level_translation_integrated_74lvc245/example/example_0011/README.md) | IC3 74LVC245 (unmatched) |

<a name="circuit-11"></a>
### Removable · X1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0055](../functional_block_memory_removable/example/example_0055/README.md) | X1 MICROSD (unmatched) |

<a name="circuit-12"></a>
### VCC rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0154](../functional_block_power_supply_bypass/example/example_0154/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-13"></a>
### +5V rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B24 · +5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Panel symbol says 1.28in against a 2.83in footprint. IC2 handles eight parallel lines. IC3 feeds X1 clock via LCD_RS. Confirm IM links before serial use. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

24 blocks · 195 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B18) | Parallel TFT and touch | Eight data lines use IC2. RD sets direction. IC3 handles commands. X± and Y± reach the resistive panel. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B19) | TFT, SD card and touch | LCD_RS clocks X1 through IC3. Separate card and panel selects. Check IM straps. X± and Y± reach the resistive panel. |
<!-- catalogue-blocks:end -->

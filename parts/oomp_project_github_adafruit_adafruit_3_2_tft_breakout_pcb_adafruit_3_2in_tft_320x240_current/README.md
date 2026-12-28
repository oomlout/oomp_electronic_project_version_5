# Adafruit 3.2in TFT 320x240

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

OOMP matched **25 of 32 eligible references (78.1%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 40 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R13, R14 | 6 | [`electronic_resistor_0805_10_ohm`](https://oom.lt/electronic_resistor_0805_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R7 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8, R9, R10, R11, R12 | 6 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | APA2112-3.3 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC2 | 74LVC245 | SO20W | No supported OOMP component family could be inferred. |
| IC3 | 74LVC245 | SO20W | No supported OOMP component family could be inferred. |
| IC4 | APX803-SAG | SOT23 | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| U$24 | DISP_LCD_6LED_240X320_50PIN | TFT_3.2IN_240X320_50PIN | Component family was inferred, but package size was not. |
| X1 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-3.2-TFT-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_3_2_tft_breakout_pcb_adafruit_3_2in_tft_320x240_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [parallel_spi](../../navigation/board_pattern/display_breakout/parallel_spi/README.md) / [example_0003](../board_pattern_display_breakout_parallel_spi/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit 3.2in TFT 320x240 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0381/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0408/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0538/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0241/README.md) |

[Reset](#circuit-1) | [Backlight](#circuit-2) | [Panel](#circuit-3) | [Series resistor](#circuit-4) | [Linear regulator](#circuit-5) | [Mode](#circuit-6) | [Pulldown](#circuit-7) | [Power and data header](#circuit-8) | [SPI header](#circuit-9) | [74lvc245](#circuit-10) | [Removable](#circuit-11) | [VCC rail bypass](#circuit-12) | [+5V rail bypass](#circuit-13)

<a name="circuit-1"></a>
### Reset · IC4 · APX803-SAG

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset · IC4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0092](../functional_block_programming_reset/example/example_0092/README.md) | IC4 APX803-SAG (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-2"></a>
### Backlight · Q1 · MMBT2222

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [example_0025](../functional_block_drive_backlight/example/example_0025/README.md) | Q1 MMBT2222 (unmatched) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R7 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

<a name="circuit-3"></a>
### Panel · U$24 · DISP_LCD_6LED_240X320_50PIN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Panel · U$24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [tft](../../navigation/functional_block/display/panel/tft/README.md) / [example_0005](../functional_block_display_panel_tft/example/example_0005/README.md) | U$24 DISP_LCD_6LED_240X320_50PIN (unmatched) |

<a name="circuit-4"></a>
### Series resistor · 6 × 10

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Series resistor · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0019](../functional_block_drive_series_resistor/example/example_0019/README.md) | [R1 10](https://oom.lt/electronic_resistor_0805_10_ohm) |
| [B5 · Series resistor · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0020](../functional_block_drive_series_resistor/example/example_0020/README.md) | [R13 10](https://oom.lt/electronic_resistor_0805_10_ohm) |
| [B6 · Series resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0021](../functional_block_drive_series_resistor/example/example_0021/README.md) | [R14 10](https://oom.lt/electronic_resistor_0805_10_ohm) |
| [B7 · Series resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0022](../functional_block_drive_series_resistor/example/example_0022/README.md) | [R2 10](https://oom.lt/electronic_resistor_0805_10_ohm) |
| [B8 · Series resistor · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0023](../functional_block_drive_series_resistor/example/example_0023/README.md) | [R3 10](https://oom.lt/electronic_resistor_0805_10_ohm) |
| [B9 · Series resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [example_0024](../functional_block_drive_series_resistor/example/example_0024/README.md) | [R4 10](https://oom.lt/electronic_resistor_0805_10_ohm) |

<a name="circuit-5"></a>
### Linear regulator · IC1 · APA2112-3.3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Linear regulator · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0018](../functional_block_power_supply_linear_regulator/example/example_0018/README.md)<br>↳ Input bypass · C5 10uF · +5V to GND<br>↳ Output bypass · C3 10uF · VCC to GND | IC1 APA2112-3.3 (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Mode · 4 × SOLDERJUMPER

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Mode · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0037](../functional_block_configuration_mode/example/example_0037/README.md) | SJ1 SOLDERJUMPER (unmatched) |
| [B12 · Mode · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0038](../functional_block_configuration_mode/example/example_0038/README.md) | SJ2 SOLDERJUMPER (unmatched) |
| [B13 · Mode · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0039](../functional_block_configuration_mode/example/example_0039/README.md) | SJ3 SOLDERJUMPER (unmatched) |
| [B14 · Mode · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0040](../functional_block_configuration_mode/example/example_0040/README.md) | SJ4 SOLDERJUMPER (unmatched) |

<a name="circuit-7"></a>
### Pulldown · 5 × 10K

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Pulldown · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0008](../functional_block_configuration_pulldown/example/example_0008/README.md) | [R10 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B16 · Pulldown · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0009](../functional_block_configuration_pulldown/example/example_0009/README.md) | [R11 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B17 · Pulldown · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0010](../functional_block_configuration_pulldown/example/example_0010/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B18 · Pulldown · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0011](../functional_block_configuration_pulldown/example/example_0011/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B19 · Pulldown · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [example_0012](../functional_block_configuration_pulldown/example/example_0012/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-8"></a>
### Power and data header · JP1 · 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1217](../functional_block_connector_header/example/example_1217/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X20ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-9"></a>
### SPI header · JP2 · 20 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B21 · SPI header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0849](../functional_block_connector_header/example/example_0849/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | [JP2 HEADER-1X20ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

<a name="circuit-10"></a>
### 74lvc245 · 2 × 74LVC245

| Circuit and taxonomy | Components |
|---|---|
| [B22 · 74lvc245 · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [example_0010](../functional_block_level_translation_integrated_74lvc245/example/example_0010/README.md) | IC2 74LVC245 (unmatched) |
| [B23 · 74lvc245 · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [example_0009](../functional_block_level_translation_integrated_74lvc245/example/example_0009/README.md) | IC3 74LVC245 (unmatched) |

<a name="circuit-11"></a>
### Removable · X1 · MICROSD

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Removable · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0042](../functional_block_memory_removable/example/example_0042/README.md) | X1 MICROSD (unmatched) |

<a name="circuit-12"></a>
### VCC rail bypass · 2 × 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · VCC rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0154](../functional_block_power_supply_bypass/example/example_0154/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B26 · VCC rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0154](../functional_block_power_supply_bypass/example/example_0154/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-13"></a>
### +5V rail bypass · C2 · 10uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · +5V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0769](../functional_block_power_supply_bypass/example/example_0769/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC1 reads APA2112-3.3 on an LP298XS symbol. Check the fitted device. IC2 handles eight parallel lines. IC3 feeds X1 clock via LCD_RS. Confirm IM links before serial use. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

27 blocks · 199 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B20) | Parallel TFT and touch | Eight data lines use IC2. RD sets direction. IC3 handles commands. X± and Y± reach the resistive panel. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B21) | TFT, SD card and touch | LCD_RS clocks X1 through IC3. Separate card and panel selects. Check IM straps. X± and Y± reach the resistive panel. |
<!-- catalogue-blocks:end -->

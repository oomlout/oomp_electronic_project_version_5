# Adafruit 3.5in 480x320 Resistive Touch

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

OOMP matched **22 of 32 eligible references (68.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C18 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C16 | 4 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C20 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_12_ohm`](https://oom.lt/electronic_resistor_0805_12_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R6, R8, R9, R11, R12 | 6 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$15, U$16, U$17 | 4 | [`mechanical_mounting_hole_3_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MM3Z24VT1G | SMADIODE | Component family was inferred, but package size was not. |
| D2 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| IC1 | MIC5225-3.3 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC2 | 74LVC245 | SO20W | No supported OOMP component family could be inferred. |
| IC3 | 74LVC245 | SO20W | No supported OOMP component family could be inferred. |
| IC4 | APX803-SAG | SOT23 | No supported OOMP component family could be inferred. |
| L1 | 10uH inductor | INDUCTOR_5X5MM_NR5040_NOTHERMALS | No supported OOMP component family could be inferred. |
| U3 | FAN5333BSX | SOT23-5@1 | No supported OOMP component family could be inferred. |
| X1 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |
| X2 | DISP_LCD_3.5IN_320X480_50PIN | TFT_3.5IN_320X480_50PIN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/3.5inch-TFT-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5in_480x320_resistive_touch_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [parallel_spi](../../navigation/board_pattern/display_breakout/parallel_spi/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/parallel_spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 3.5in 480x320 Resistive Touch modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Drive](#drive-blocks) | [Configuration](#configuration-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_f37081](../../navigation/functional_block/programming/reset/adafruit/adaf_f37081/README.md) | IC4 APX803-SAG (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_e2a1e0](../../navigation/functional_block/drive/backlight/adafruit/adaf_e2a1e0/README.md) | U3 FAN5333BSX (unmatched) · L1 10uH inductor (unmatched) · D1 MM3Z24VT1G (unmatched) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [D4 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) · [R1 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) · [R2 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [C18 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C20 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Bus selection](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [adafruit](../../navigation/functional_block/configuration/mode/adafruit/README.md) / [adaf_9f757f_b5](../../navigation/functional_block/configuration/mode/adafruit/adaf_9f757f_b5/README.md) | SJ3 SOLDERJUMPER (unmatched) · [R11 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B8 · Pulldown](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pulldown](../../navigation/functional_block/configuration/pulldown/README.md) / [adafruit](../../navigation/functional_block/configuration/pulldown/adafruit/README.md) / [adaf_f37081_b15](../../navigation/functional_block/configuration/pulldown/adafruit/adaf_f37081_b15/README.md) | [R12 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · LCD panel 320 x 480](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_e2a1e0](../../navigation/functional_block/display/panel/adafruit/adaf_e2a1e0/README.md) | X2 DISP_LCD_3.5IN_320X480_50PIN (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_f37081](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_f37081/README.md) | IC1 MIC5225-3.3 (unmatched) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_1edd22](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_1edd22/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_e2a1e0](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_e2a1e0/README.md) | [C16 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B16 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f1f7d9_b18_revision_2](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f1f7d9_b18_revision_2/README.md) | [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e2a1e0](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e2a1e0/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B7 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_e2a1e0_b7](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_e2a1e0_b7/README.md) | [R9 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Parallel TFT and touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f37081](../../navigation/functional_block/connector/header/adafruit/adaf_f37081/README.md) | [JP1 HEADER-1X20ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B10 · TFT, SD card and touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_e2a1e0](../../navigation/functional_block/connector/header/adafruit/adaf_e2a1e0/README.md) | [JP2 HEADER-1X20ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 74lvc245](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/README.md) / [adaf_f37081](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/adaf_f37081/README.md) | IC2 74LVC245 (unmatched) |
| [B12 · 74lvc245](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc245](../../navigation/functional_block/level_translation/integrated/74lvc245/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/README.md) / [adaf_f37081_b21](../../navigation/functional_block/level_translation/integrated/74lvc245/adafruit/adaf_f37081_b21/README.md) | IC3 74LVC245 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_e2a1e0](../../navigation/functional_block/memory/removable/adafruit/adaf_e2a1e0/README.md) | X1 MICROSD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

D4 couples LCD_LITE to SHDN. U3 has a FAN5331 symbol with FAN5333BSX value. IC2 handles eight parallel lines. IC3 feeds X1 clock via LCD_WR. Confirm IM links before serial use. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 194 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B9) | Parallel TFT and touch | Eight data lines use IC2. RD sets direction. IC3 handles commands. X± and Y± reach the resistive panel. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B10) | TFT, SD card and touch | LCD_WR clocks X1 through IC3. Separate card and panel selects. Check IM straps. X± and Y± reach the resistive panel. |
<!-- catalogue-blocks:end -->

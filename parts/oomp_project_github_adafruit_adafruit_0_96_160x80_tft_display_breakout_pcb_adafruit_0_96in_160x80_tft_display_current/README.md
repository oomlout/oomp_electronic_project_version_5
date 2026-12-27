# Adafruit 0.96in 160x80 TFT Display

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_0_96_160x80_tft_display_breakout_pcb_adafruit_0_96in_160x80_tft_display_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_0_96_160x80_tft_display_breakout_pcb_adafruit_0_96in_160x80_tft_display_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 16 eligible references (62.5%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 30 footprints. The last render placed 8 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R8 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$9, U$10 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | MICROSD | MICROSD | Component family was inferred, but package size was not. |
| IC5 | APX803 | SOT23 | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222 | SOT23-WIDE | Component family was inferred, but package size was not. |
| U2 | MIC5225-3.3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | 74HC4050D | SOIC16 | No supported OOMP component family could be inferred. |
| U$2 | DISP_LCD_0.9IN_160X80 | TFT_0.96IN_160X80 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **29 DRC violations** (4 errors and 25 warnings) and **13 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-0.96-160x80-TFT-Display-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_0_96_160x80_tft_display_breakout_pcb_adafruit_0_96in_160x80_tft_display_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [spi](../../navigation/board_pattern/display_breakout/spi/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 160x80 TFT modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks) | [Drive](#drive-blocks) | [Memory](#memory-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Host header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [spi_eleven](../../navigation/functional_block/connector/header/spi_eleven/README.md) / [adafruit](../../navigation/functional_block/connector/header/spi_eleven/adafruit/README.md) / [adaf_4cad27](../../navigation/functional_block/connector/header/spi_eleven/adafruit/adaf_4cad27/README.md) | [JP1 HEADER-1X11](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Hex buffer](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/README.md) / [adaf_4cad27](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/adaf_4cad27/README.md) | U3 74HC4050D (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · SPI TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [spi_tft](../../navigation/functional_block/display/panel/spi_tft/README.md) / [160x80](../../navigation/functional_block/display/panel/spi_tft/160x80/README.md) / [adafruit](../../navigation/functional_block/display/panel/spi_tft/160x80/adafruit/README.md) / [adaf_4cad27](../../navigation/functional_block/display/panel/spi_tft/160x80/adafruit/adaf_4cad27/README.md) | U$2 DISP_LCD_0.9IN_160X80 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5225/adafruit/README.md) / [adaf_abac98](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5225/adafruit/adaf_abac98/README.md) | U2 MIC5225-3.3 (unmatched) · [C2 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C1 10µF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · TFT reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [supervisor](../../navigation/functional_block/programming/reset/supervisor/README.md) / [adafruit](../../navigation/functional_block/programming/reset/supervisor/adafruit/README.md) / [adaf_4cad27](../../navigation/functional_block/programming/reset/supervisor/adafruit/adaf_4cad27/README.md) | IC5 APX803 (unmatched) · [R2 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Backlight](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [npn_low_side](../../navigation/functional_block/drive/backlight/npn_low_side/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/npn_low_side/adafruit/README.md) / [adaf_4cad27](../../navigation/functional_block/drive/backlight/npn_low_side/adafruit/adaf_4cad27/README.md) | Q1 MMBT2222 (unmatched) · [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R8 10K](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R5 22](https://oom.lt/electronic_resistor_0603_22_ohm) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · microSD](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cad27&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [microsd](../../navigation/functional_block/memory/removable/microsd/README.md) / [spi](../../navigation/functional_block/memory/removable/microsd/spi/README.md) / [adafruit](../../navigation/functional_block/memory/removable/microsd/spi/adafruit/README.md) / [adaf_4cad27](../../navigation/functional_block/memory/removable/microsd/spi/adafruit/adaf_4cad27/README.md) | CN1 MICROSD (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers six lines. The TFT and microSD share clock and MOSI. Card MISO goes directly to JP1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 74 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check IC5 identity and reset drive. C3 is drawn at CN1 but placed near U3. Verify the panel pinout.
<!-- catalogue-blocks:end -->

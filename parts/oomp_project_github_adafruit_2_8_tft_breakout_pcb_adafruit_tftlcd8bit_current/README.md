# Adafruit_tftlcd8bit

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 17 eligible references (64.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 24 footprints. The last render placed 11 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_47_ohm`](https://oom.lt/electronic_resistor_0805_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| UNK1X20BREAKOUT0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_20_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | ILI9325_28TFT | ILI9325_28INCH_TS | Component family was inferred, but package size was not. |
| IC1 | LP298XS | SOT23-5L | No supported OOMP component family could be inferred. |
| IC2 | 74245DWACT | SO20W | No supported OOMP component family could be inferred. |
| IC3 | 74245DWACT | SO20W | No supported OOMP component family could be inferred. |
| Q1 | 2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| UNK2X10BREAKOUT0 | PINHD-2X10 | 2X10 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **184 DRC violations** (6 errors and 178 warnings) and **12 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/2.8-TFT-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [parallel](../../navigation/board_pattern/display_breakout/parallel/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit tftlcd8bit modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Four LED returns](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_260c02_b1](../../navigation/functional_block/drive/backlight/adafruit/adaf_260c02_b1/README.md) | Q1 2222 (unmatched) · [R1 47](https://oom.lt/electronic_resistor_0805_47_ohm) · [R2 47](https://oom.lt/electronic_resistor_0805_47_ohm) · [R3 47](https://oom.lt/electronic_resistor_0805_47_ohm) · [R4 47](https://oom.lt/electronic_resistor_0805_47_ohm) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · ILI9325_28TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [ili9325](../../navigation/functional_block/display/panel/ili9325/README.md) / [adafruit](../../navigation/functional_block/display/panel/ili9325/adafruit/README.md) / [adaf_260c02](../../navigation/functional_block/display/panel/ili9325/adafruit/adaf_260c02/README.md) | CN1 ILI9325_28TFT (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · LP298XS](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [lp298](../../navigation/functional_block/power_supply/linear_regulator/lp298/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/lp298/adafruit/README.md) / [adaf_260c02](../../navigation/functional_block/power_supply/linear_regulator/lp298/adafruit/adaf_260c02/README.md) | IC1 LP298XS (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C5 2.2uF+](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fa8031/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_260c02](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_260c02/README.md) | [C1 2.2uF+](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · 74act245](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74act245](../../navigation/functional_block/communication/buffer/74act245/README.md) / [adafruit](../../navigation/functional_block/communication/buffer/74act245/adafruit/README.md) / [adaf_260c02](../../navigation/functional_block/communication/buffer/74act245/adafruit/adaf_260c02/README.md) | IC2 74ACT245DW (unmatched) |
| [B5 · 74act245](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [buffer](../../navigation/functional_block/communication/buffer/README.md) / [74act245](../../navigation/functional_block/communication/buffer/74act245/README.md) / [adafruit](../../navigation/functional_block/communication/buffer/74act245/adafruit/README.md) / [adaf_260c02_b5](../../navigation/functional_block/communication/buffer/74act245/adafruit/adaf_260c02_b5/README.md) | IC3 74ACT245DW (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Parallel TFT and touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_260c02](../../navigation/functional_block/connector/header/adafruit/adaf_260c02/README.md) | [UNK1X20BREAKOUT0 PINHD-1X20](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_20_pin) |
| [B7 · Parallel TFT and touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_260c02_b7](../../navigation/functional_block/connector/header/adafruit/adaf_260c02_b7/README.md) | UNK2X10BREAKOUT0 PINHD-2X10 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Both breakout rows expose the eight data lines via IC2. IC3 buffers commands. Panel touch contacts bypass both buffers. Check 74ACT245DW supply and fitted variant. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 145 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [UNK1X20BREAKOUT0](oomp_normalized/presentation/functional_blocks.html#B6) | Parallel TFT and touch | LCD_DATA1 to LCD_DATA8 enter IC2. RD sets direction. LCD_LITE drives R5. X± and Y± connect directly to CN1. |
| [UNK2X10BREAKOUT0](oomp_normalized/presentation/functional_blocks.html#B7) | Parallel TFT and touch | LCD_DATA1 to LCD_DATA8 enter IC2. RD sets direction. LCD_LITE drives R5. X± and Y± connect directly to CN1. |
<!-- catalogue-blocks:end -->

# tfttouchshield

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_8_inch_tft_shield_pcb_2_8_inch_tft_shield_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_8_inch_tft_shield_pcb_2_8_inch_tft_shield_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 18 eligible references (55.6%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 25 footprints. The last render placed 10 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN2 | ILI9325_28TFT | ILI9325_28INCH_TS | Component family was inferred, but package size was not. |
| IC1 | 74245DWACT | SO20W | No supported OOMP component family could be inferred. |
| IC3 | 74245DWACT | SO20W | No supported OOMP component family could be inferred. |
| IC4 | ADP122 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC5 | AXP083-SAG | SOT23 | No supported OOMP component family could be inferred. |
| Q1 | 2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| U$2 | ARDUINO-NOHOLE | ARDUINO-NOHOLE | No supported OOMP component family could be inferred. |
| U$3 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **142 DRC violations** (8 errors and 134 warnings) and **20 unconnected items**. 8 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit_2.8_Inch_TFT_Shield_PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_8_inch_tft_shield_pcb_2_8_inch_tft_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [parallel](../../navigation/board_pattern/display_shield/parallel/README.md) / [adafruit](../../navigation/board_pattern/display_shield/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="2.8 Inch TFT Shield modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Logic](#logic-blocks) | [Memory](#memory-blocks) | [Programming](#programming-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/drive/backlight/adafruit/adaf_945ab4/README.md) | Q1 2222 (unmatched) · [R1 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R2 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R3 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R4 22](https://oom.lt/electronic_resistor_0805_22_ohm) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · ILI9325_28TFT](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [tft](../../navigation/functional_block/display/panel/tft/README.md) / [adafruit](../../navigation/functional_block/display/panel/tft/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/display/panel/tft/adafruit/adaf_945ab4/README.md) | CN2 ILI9325_28TFT (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · ADP122](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/power_supply/linear_regulator/adafruit/adaf_945ab4/README.md) | IC4 ADP122 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fa8031/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fa8031/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_945ab4/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/configuration/strap/adafruit/adaf_945ab4/README.md) | PIN3 SJ (unmatched) |
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_945ab4_b5](../../navigation/functional_block/configuration/strap/adafruit/adaf_945ab4_b5/README.md) | RD0 SJ (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_945ab4_b6](../../navigation/functional_block/configuration/strap/adafruit/adaf_945ab4_b6/README.md) | VCC0 SJ (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/connector/arduino/adafruit/adaf_945ab4/README.md) | U$2 ARDUINO-NOHOLE (unmatched) |

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_945ab4/README.md) | IC1 74ACT245DW (unmatched) |
| [B9 · Bus transceiver](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [bus_transceiver](../../navigation/functional_block/logic/bus_transceiver/README.md) / [adafruit](../../navigation/functional_block/logic/bus_transceiver/adafruit/README.md) / [adaf_945ab4_b9](../../navigation/functional_block/logic/bus_transceiver/adafruit/adaf_945ab4_b9/README.md) | IC3 74ACT245DW (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/memory/removable/adafruit/adaf_945ab4/README.md) | U$3 MICROSD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=945ab4&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_945ab4](../../navigation/functional_block/programming/reset/adafruit/adaf_945ab4/README.md) | IC5 AXP083-SAG (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC4 reads ADP122 against the library name. IC1 carries eight LCD data lines. The card shares LCD_DATA4 and LCD_DATA6. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 154 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$2](oomp_normalized/presentation/functional_blocks.html#B7) | Arduino display and card I/O | Eight LCD data lines share the rows with control pins. Card signals reuse LCD_DATA4 and LCD_DATA6. |
<!-- catalogue-blocks:end -->

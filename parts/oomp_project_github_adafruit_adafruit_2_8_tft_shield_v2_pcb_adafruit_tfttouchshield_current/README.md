# Adafruit tfttouchshield v2.2

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 24 eligible references (62.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 44 other references. The PCB contains 36 footprints. The last render placed 14 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5 | 3 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_68_ohm`](https://oom.lt/electronic_resistor_0805_68_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5, R9 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R6, R7, R8 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC4 | MIC5225-3.3 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC5 | AXP803 | SOT23 | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| SW1 | SPST_TACT-EVQQ2 | EVQ-Q2 | No supported OOMP component family could be inferred. |
| U2 | STMPE610 | QFN16_3MM | No supported OOMP component family could be inferred. |
| U3 | 74HC4050 | SOIC16 | No supported OOMP component family could be inferred. |
| U$2 | DISP_LCD_1.28IN_240X320_50PIN | TFT_2.83IN_240X320_50PIN | No supported OOMP component family could be inferred. |
| U$3 | MICROSD | MICROSD | No supported OOMP component family could be inferred. |
| U$17 | ARDUINO_R3_ICSPSMT | ARDUINOR3_ICSP_SMT | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **192 DRC violations** (82 errors and 110 warnings) and **18 unconnected items**. 9 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/adafruit/Adafruit-2.8-TFT-Shield-v2-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_2_8_tft_shield_v2_pcb_adafruit_tfttouchshield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [spi](../../navigation/board_pattern/display_shield/spi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/spi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit tfttouchshield modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Drive](#drive-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/programming/reset/adafruit/adaf_f142cf/README.md) | IC5 AXP803 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [D1 1N4148](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backlight switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/drive/backlight/adafruit/adaf_f142cf/README.md) | Q1 MMBT2222 (unmatched) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R9 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · PIN3 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · TFT and LED feeds](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/display/panel/adafruit/adaf_f142cf/README.md) | U$2 DISP_LCD_1.28IN_240X320_50PIN (unmatched) · [R1 68](https://oom.lt/electronic_resistor_0805_68_ohm) · [R2 68 ohm](https://oom.lt/electronic_resistor_0805_68_ohm) · [R3 68 ohm](https://oom.lt/electronic_resistor_0805_68_ohm) · [R4 68 ohm](https://oom.lt/electronic_resistor_0805_68_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_f142cf/README.md) | IC4 MIC5225-3.3 (unmatched) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B19 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f142cf/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f142cf_b20](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f142cf_b20/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f142cf_b21](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f142cf_b21/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_f142cf_b22](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_f142cf_b22/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_f142cf/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B6 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_f142cf_b6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_f142cf_b6/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/configuration/strap/adafruit/adaf_f142cf/README.md) | ICSP_CLK0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f142cf_b8](../../navigation/functional_block/configuration/strap/adafruit/adaf_f142cf_b8/README.md) | ICSP_SI0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f142cf_b9](../../navigation/functional_block/configuration/strap/adafruit/adaf_f142cf_b9/README.md) | ICSP_SI1 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B10 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f142cf_b10](../../navigation/functional_block/configuration/strap/adafruit/adaf_f142cf_b10/README.md) | ICSP_SO0 SOLDERJUMPERREFLOW_NOPASTE (unmatched) |
| [B11 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f142cf_b11](../../navigation/functional_block/configuration/strap/adafruit/adaf_f142cf_b11/README.md) | SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B12 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f142cf_b12](../../navigation/functional_block/configuration/strap/adafruit/adaf_f142cf_b12/README.md) | SJ2 SOLDERJUMPER_CLOSED (unmatched) |
| [B13 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [adafruit](../../navigation/functional_block/configuration/strap/adafruit/README.md) / [adaf_f142cf_b13](../../navigation/functional_block/configuration/strap/adafruit/adaf_f142cf_b13/README.md) | SJ3 SOLDERJUMPER_CLOSED (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [adafruit](../../navigation/functional_block/connector/arduino/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/connector/arduino/adafruit/adaf_f142cf/README.md) | U$17 ARDUINO_R3_ICSPSMT (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/input/switch/adafruit/adaf_f142cf/README.md) | SW1 SPST_TACT-EVQQ2 (unmatched) |
| [B16 · Stmpe610](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [stmpe610](../../navigation/functional_block/input/touch/stmpe610/README.md) / [adafruit](../../navigation/functional_block/input/touch/stmpe610/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/input/touch/stmpe610/adafruit/adaf_f142cf/README.md) | U2 STMPE610 (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 74hc4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/level_translation/integrated/74hc4050/adafruit/adaf_f142cf/README.md) | U3 74HC4050 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B18 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f142cf&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_f142cf](../../navigation/functional_block/memory/removable/adafruit/adaf_f142cf/README.md) | U$3 MICROSD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The 1.28IN symbol conflicts with 2.83IN lands and 2.8 in legend. U2 uses RT_CS_3V. Check SPI links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 191 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The original display device says 1.28IN while its footprint says 2.83IN and the board legend says 2.8 inches. Verify module and connector fit.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U$17](oomp_normalized/presentation/functional_blocks.html#B14) | Arduino display and touch | Check ICSP links. Display, touch and card have separate select signals. |
<!-- catalogue-blocks:end -->

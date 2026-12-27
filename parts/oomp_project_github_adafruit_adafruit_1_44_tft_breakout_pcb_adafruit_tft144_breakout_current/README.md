# Adafruit TFT144 Breakout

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

OOMP matched **9 of 14 eligible references (64.3%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_11_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q3 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$7, U$8, U$9, U$10 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC1 | 4050D | SO16 | No supported OOMP component family could be inferred. |
| IC2 | mic5225-3.3 | SOT23-5L | No supported OOMP component family could be inferred. |
| Q2 | MICROSD | MICROSD | Component family was inferred, but package size was not. |
| R3 | ~2.2K | 0805-NO | The component value could not be normalized into an OOMP ID. |
| TFT2 | DISP_LCD_FPC1441609 | TFT_FPC1441609 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-1.44-TFT-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_1_44_tft_breakout_pcb_adafruit_tft144_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [adafruit](../../navigation/board_pattern/display_breakout/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit TFT144 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight drive](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_5a5393](../../navigation/functional_block/drive/backlight/adafruit/adaf_5a5393/README.md) | [Q3 BSS138](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) · R3 ~2.2K (unmatched) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · DISP_LCD_FPC1441609](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_5a5393](../../navigation/functional_block/display/panel/adafruit/adaf_5a5393/README.md) | TFT2 DISP_LCD_FPC1441609 (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · mic5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic522533](../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/README.md) / [adaf_5a5393](../../navigation/functional_block/power_supply/linear_regulator/mic522533/adafruit/adaf_5a5393/README.md) | IC2 mic5225-3.3 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_3fe99a_b15](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_3fe99a_b15/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · TFT and card SPI](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5a5393](../../navigation/functional_block/connector/header/adafruit/adaf_5a5393/README.md) | [JP1 HEADER-1X1176MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_11_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · 4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [4050](../../navigation/functional_block/level_translation/integrated/4050/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/4050/adafruit/README.md) / [adaf_f23141](../../navigation/functional_block/level_translation/integrated/4050/adafruit/adaf_f23141/README.md) | IC1 4050D (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [adafruit](../../navigation/functional_block/memory/removable/adafruit/README.md) / [adaf_f23141](../../navigation/functional_block/memory/removable/adafruit/adaf_f23141/README.md) | Q2 MICROSD (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

LITE drives Q3, pulled up by R3. LEDK goes to the drain. SCK and MOSI are shared by TFT and microSD. MISO comes directly from Q2. Separate chip selects.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 67 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B4) | TFT and card SPI | IC1 buffers SCK, MOSI, both selects, DC and reset. MISO returns from Q2. LITE drives Q3. |
<!-- catalogue-blocks:end -->

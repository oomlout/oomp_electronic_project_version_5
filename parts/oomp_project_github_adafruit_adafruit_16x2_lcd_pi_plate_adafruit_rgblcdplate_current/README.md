# adafruit_rgblcdplate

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

OOMP matched **0 of 12 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BLUE0 | 220 | 0207_10 | No supported OOMP component family could be inferred. |
| DOWN0 | 10-XX | B3F-10XX | Component family was inferred, but package size was not. |
| GREEN0 | 330 | 0207_10 | No supported OOMP component family could be inferred. |
| IC1 | MCP23017SP2 | DIL28-3-ROUND | No supported OOMP component family could be inferred. |
| LEFT0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| RED0 | 220 | 0207_10 | Component family was inferred, but package size was not. |
| RIGHT0 | 10-XX | B3F-10XX | PCB pad count or mounting type conflicts with the inferred part. |
| SELECT0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |
| TM1 | 10K | 6MM | No supported OOMP component family could be inferred. |
| U$1 | HD44780LCD_RGBLONGPINS | LCD1602-RGB | No supported OOMP component family could be inferred. |
| U$4 | RASPBERRYPI_BB | RASBERRYPI_SHIELD | No supported OOMP component family could be inferred. |
| UP0 | 10-XX | B3F-10XX | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-16x2-LCD-Pi-Plate)


<!-- catalogue-blocks:start -->
## Functional blocks

A0–2 are on GND with jumper pads 2 and 3 also grounded. Pad 1 on each is +5V. Do not infer selection. U$4.1 has no original contacts despite exported 3.3V. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 108 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.
<!-- catalogue-blocks:end -->

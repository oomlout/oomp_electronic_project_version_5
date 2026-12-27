# Hardware/ProtoScrewShield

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

OOMP matched **0 of 11 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M083.5MM-8 | SCREWTERMINAL-3.5MM-8 | No supported OOMP component family could be inferred. |
| JP2 | M063.5MM-6 | SCREWTERMINAL-3.5MM-6 | No supported OOMP component family could be inferred. |
| JP3 | M04SCREW | SCREWTERMINAL-3.5MM-4 | No supported OOMP component family could be inferred. |
| JP4 | M083.5MM-8 | SCREWTERMINAL-3.5MM-8 | No supported OOMP component family could be inferred. |
| JP5 | M083.5MM-8 | SCREWTERMINAL-3.5MM-8 | No supported OOMP component family could be inferred. |
| JP6 | M023.5MM | SCREWTERMINAL-3.5MM-2 | No supported OOMP component family could be inferred. |
| LED1 | LED5MM | LED5MM | Component family was inferred, but package size was not. |
| R1 | 330 | AXIAL-0.3 | Component family was inferred, but package size was not. |
| S1 | Reset | TACTILE-PTH | No supported OOMP component family could be inferred. |
| S2 | General | TACTILE-PTH | No supported OOMP component family could be inferred. |
| U1 | ARDUINO_SHIELD | DUEMILANOVE_SHIELD_NOHOLES | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/ProtoScrewShield)


<!-- catalogue-blocks:start -->
## Functional blocks

S2 grounds A5. The D13 indicator and RST switch serve different host lines.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 72 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U1](oomp_normalized/presentation/functional_blocks.html#B2) | Arduino prototyping rows | D0 to D13 and A0 to A5 accompany AREF, RST, VIN and the supply rails. |
<!-- catalogue-blocks:end -->

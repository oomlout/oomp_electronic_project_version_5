# Hardware/Lumenati_3x3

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

OOMP matched **6 of 18 eligible references (33.3%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 6 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6 | 3 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Input | SFE_Connectors:1X04_NO_SILK | No supported OOMP component family could be inferred. |
| J2 | Output | SFE_Connectors:1X04_NO_SILK | No supported OOMP component family could be inferred. |
| Ref** | Val** | Pete:STAND-OFF_115_2 | Component family was inferred, but package size was not. |
| U1 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U2 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U3 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U4 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U5 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U6 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U7 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U8 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U9 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Lumenati_3x3)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lumenati_3x3_lumenati_3x3_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) / [sparkfun](../../navigation/board_pattern/lighting/addressable_led/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lumenati 3x3 modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Connector](#connector-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · APA102 U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b1](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b1/README.md) | U1 APA102 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · APA102 U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b2](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b2/README.md) | U2 APA102 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B3 · APA102 U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b3](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b3/README.md) | U3 APA102 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · APA102 U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b4](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b4/README.md) | U5 APA102 (unmatched) · [C5 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B5 · APA102 U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b5](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b5/README.md) | U6 APA102 (unmatched) · [C6 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B6 · APA102 U9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b6](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b6/README.md) | U9 APA102 (unmatched) · [C4 0.22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |
| [B9 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b9](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b9/README.md) | U4 APA102 (unmatched) |
| [B10 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b10_revision_2](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b10_revision_2/README.md) | U7 APA102 (unmatched) |
| [B11 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_dd607c_b11_revision_2](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_dd607c_b11_revision_2/README.md) | U8 APA102 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · LED chain input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_dd607c_b7](../../navigation/functional_block/connector/header/sparkfun/spar_dd607c_b7/README.md) | J1 Input (unmatched) |
| [B8 · LED chain output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dd607c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_dd607c_b8_revision_2](../../navigation/functional_block/connector/header/sparkfun/spar_dd607c_b8_revision_2/README.md) | J2 Output (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 to U9 form a serpentine chain. C4 to C6 sit between rows. Pairing uses the nearest centre only.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 74 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B7) | LED chain input | CI and DI reach U1 clock and data inputs alongside +5V and GND. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B8) | LED chain output | CO and DO on U9 provide clock and data for a further LED stage. |
<!-- catalogue-blocks:end -->

# Hardware/Lumenati_8-Stick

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

OOMP matched **4 of 15 eligible references (26.7%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 6 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | CONN_041X04_NO_SILK | SFE_Connectors:1X04_NO_SILK | Component family was inferred, but package size was not. |
| J2 | CONN_041X04_NO_SILK | SFE_Connectors:1X04_NO_SILK | Component family was inferred, but package size was not. |
| Ref** | Val** | Pete:STAND-OFF_115_2 | Component family was inferred, but package size was not. |
| U1 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U2 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U3 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U4 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U5 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U6 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U7 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |
| U8 | APA102 | Pete:APA102_3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Lumenati_8-Stick)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lumenati_8_stick_lumenati_8_stick_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) / [sparkfun](../../navigation/board_pattern/lighting/addressable_led/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lumenati 8 Stick modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · APA102 U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_fd6705_b2](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_fd6705_b2/README.md) | U2 APA102 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · APA102 U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_eb0c83_b2](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_eb0c83_b2/README.md) | U4 APA102 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B3 · APA102 U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_eb0c83_b3](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_eb0c83_b3/README.md) | U5 APA102 (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B4 · APA102 U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_eb0c83_b4](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_eb0c83_b4/README.md) | U7 APA102 (unmatched) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_eb0c83_b9](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_eb0c83_b9/README.md) | U1 APA102 (unmatched) |
| [B10 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_eb0c83_b10_revision_2](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_eb0c83_b10_revision_2/README.md) | U3 APA102 (unmatched) |
| [B11 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_eb0c83_b11_revision_2](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_eb0c83_b11_revision_2/README.md) | U6 APA102 (unmatched) |
| [B12 · Addressable led](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [sparkfun](../../navigation/functional_block/indicator/addressable_led/sparkfun/README.md) / [spar_eb0c83_b12_revision_2](../../navigation/functional_block/indicator/addressable_led/sparkfun/spar_eb0c83_b12_revision_2/README.md) | U8 APA102 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_eb0c83_b5](../../navigation/functional_block/configuration/strap/sparkfun/spar_eb0c83_b5/README.md) | JP1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_eb0c83_b6](../../navigation/functional_block/configuration/strap/sparkfun/spar_eb0c83_b6/README.md) | JP2 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · LED chain input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fd6705_b6](../../navigation/functional_block/connector/header/sparkfun/spar_fd6705_b6/README.md) | J1 CONN_041X04_NO_SILK (unmatched) |
| [B8 · LED chain output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eb0c83&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_fd6705_b7](../../navigation/functional_block/connector/header/sparkfun/spar_fd6705_b7/README.md) | J2 CONN_041X04_NO_SILK (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 to U8 feed edge rows via JP1 clock and JP2 data. B.Cu bridges both links. Cut state unknown. Each bypass lies between two LEDs. Pairing uses the nearest centre.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 68 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B7) | LED chain input | CI and DI reach U1 clock and data inputs alongside +5V and GND. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B8) | LED chain output | CO and DO reach JP1 and JP2 respectively. The clock and data path depends on link configuration. |
<!-- catalogue-blocks:end -->

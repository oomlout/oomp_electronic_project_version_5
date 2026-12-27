# Hardware/TeensyView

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

OOMP matched **8 of 9 eligible references (88.9%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4 | 4 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_1206_4_7_micro_farad`](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| OLED1 | 32x128 OLED | OLED-UG-2832TSWGG01-REAR | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/TeensyView)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_teensy_view_teensy_view_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [host_shield](../../navigation/board_pattern/host_shield/README.md) / [display](../../navigation/board_pattern/host_shield/display/README.md) / [sparkfun](../../navigation/board_pattern/host_shield/display/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Teensy View modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks) | [Test](#test-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [sparkfun](../../navigation/functional_block/display/panel/sparkfun/README.md) / [spar_df672c](../../navigation/functional_block/display/panel/sparkfun/spar_df672c/README.md) | OLED1 32x128 OLED (unmatched) · [R1 390k](https://oom.lt/electronic_resistor_0603_390000_ohm) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) · [C5 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C6 4.7uF](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [sparkfun](../../navigation/functional_block/configuration/pullup/sparkfun/README.md) / [spar_df672c](../../navigation/functional_block/configuration/pullup/sparkfun/spar_df672c/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B3 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_df672c](../../navigation/functional_block/configuration/strap/sparkfun/spar_df672c/README.md) | JP1 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B4 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_df672c_b4](../../navigation/functional_block/configuration/strap/sparkfun/spar_df672c_b4/README.md) | JP2 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B5 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_df672c_b5](../../navigation/functional_block/configuration/strap/sparkfun/spar_df672c_b5/README.md) | JP3 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_df672c_b6](../../navigation/functional_block/configuration/strap/sparkfun/spar_df672c_b6/README.md) | JP4 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_df672c_b7](../../navigation/functional_block/configuration/strap/sparkfun/spar_df672c_b7/README.md) | JP5 JUMPER-SMT_3_1-NC_TRACE_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · OLED data and control options](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_df672c](../../navigation/functional_block/connector/header/sparkfun/spar_df672c/README.md) | J1 DNP (unmatched) |
| [B9 · OLED clock and control options](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_df672c_b9](../../navigation/functional_block/connector/header/sparkfun/spar_df672c_b9/README.md) | J2 DNP (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_df672c](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_df672c/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_df672c](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_df672c/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0402_1_micro_farad) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df672c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_df672c](../../navigation/functional_block/test/contact/sparkfun/spar_df672c/README.md) | TP1 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 to JP5 select CS, SDIN, SCLK, reset and D/C from J1 and J2. Both headers are marked DNP. C3 and C4 are flying capacitors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 75 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B8) | OLED data and control options | Optional unpopulated header. Jumpers select CS on 12, SDIN on 9 or 13, D/C on 7 and reset on 4. Includes ground. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B9) | OLED clock and control options | Optional unpopulated header. Jumpers select CS on 8, SCLK on 1 or 2, D/C on 9 and reset on 3. Includes VCC. |
<!-- catalogue-blocks:end -->

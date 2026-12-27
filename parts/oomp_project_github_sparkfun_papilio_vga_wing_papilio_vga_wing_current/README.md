# Hardware/Papilio-VGA_Wing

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

OOMP matched **8 of 11 eligible references (72.7%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R5, R6, R7, R8 | 6 | [`electronic_resistor_0402_270_ohm`](https://oom.lt/electronic_resistor_0402_270_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP3 | DB15 | DB15 | No supported OOMP component family could be inferred. |
| R1 | 82.5 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 82.5 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Papilio_VGA_Wing)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_papilio_vga_wing_papilio_vga_wing_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [passive_adapter](../../navigation/board_pattern/passive_adapter/README.md) / [video](../../navigation/board_pattern/passive_adapter/video/README.md) / [sparkfun](../../navigation/board_pattern/passive_adapter/video/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Papilio VGA Wing modules">](oomp_normalized/presentation/module_square.svg)

[Analog](#analog-blocks) | [Connector](#connector-blocks)

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RED sum](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_8a2c27](../../navigation/functional_block/analog/resistor/sparkfun/spar_8a2c27/README.md) | [R3 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R6 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B2 · GREEN sum](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_8a2c27_b2](../../navigation/functional_block/analog/resistor/sparkfun/spar_8a2c27_b2/README.md) | [R4 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R7 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B3 · BLUE sum](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_8a2c27_b3](../../navigation/functional_block/analog/resistor/sparkfun/spar_8a2c27_b3/README.md) | [R5 270](https://oom.lt/electronic_resistor_0402_270_ohm) · [R8 270](https://oom.lt/electronic_resistor_0402_270_ohm) |
| [B4 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/series_resistor/sparkfun/README.md) / [spar_8a2c27](../../navigation/functional_block/analog/series_resistor/sparkfun/spar_8a2c27/README.md) | [R1 82.5](https://oom.lt/electronic_resistor_0402_82_5_ohm) (candidate) |
| [B5 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/series_resistor/sparkfun/README.md) / [spar_8a2c27_b5](../../navigation/functional_block/analog/series_resistor/sparkfun/spar_8a2c27_b5/README.md) | [R2 82.5](https://oom.lt/electronic_resistor_0402_82_5_ohm) (candidate) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · D sub](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [d_sub](../../navigation/functional_block/connector/d_sub/README.md) / [sparkfun](../../navigation/functional_block/connector/d_sub/sparkfun/README.md) / [spar_8a2c27](../../navigation/functional_block/connector/d_sub/sparkfun/spar_8a2c27/README.md) | JP3 DB15 (unmatched) |
| [B7 · Wing power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_f00eb8](../../navigation/functional_block/connector/header/sparkfun/spar_f00eb8/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B8 · VGA controls](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8a2c27&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_8a2c27](../../navigation/functional_block/connector/header/sparkfun/spar_8a2c27/README.md) | [JP2 M081X08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two equal 270 ohm legs per colour. Each sync line uses 82.5 ohms. JP1 3.3V has no peer.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 43 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Wing power | Pin 1 shares GND with JP3. Pin 3 has only the 3.3V label. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B8) | VGA controls | Two signals per colour feed the resistor pairs. VSYNC and HSYNC go via R2 and R1. |
<!-- catalogue-blocks:end -->

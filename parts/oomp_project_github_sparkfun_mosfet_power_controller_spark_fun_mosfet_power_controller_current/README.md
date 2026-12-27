# Hardware/SparkFun_MOSFET_Power_Controller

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

OOMP matched **4 of 12 eligible references (33.3%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 15 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP2, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BH1 | TRIG+ | BUTTONHOLE | No supported OOMP component family could be inferred. |
| BH2 | TRIG- | BUTTONHOLE | No supported OOMP component family could be inferred. |
| BH3 | OUT+ | BUTTONHOLE | No supported OOMP component family could be inferred. |
| BH4 | OUT- | BUTTONHOLE | No supported OOMP component family could be inferred. |
| JP1 | JST-SMT | JST-2-SMD | No supported OOMP component family could be inferred. |
| JP3 | JST-PTH | JST-2-PTH-NS | No supported OOMP component family could be inferred. |
| JP4 | JST-PTH | JST-2-PTH-NS | No supported OOMP component family could be inferred. |
| Q1 | FDS6630A | SO08 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MOSFET_Power_Controller)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75a700) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mosfet_power_controller_spark_fun_mosfet_power_controller_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [drive](../../navigation/board_pattern/drive/README.md) / [load_switch](../../navigation/board_pattern/drive/load_switch/README.md) / [sparkfun](../../navigation/board_pattern/drive/load_switch/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun MOSFET Power Controller modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Connector](#connector-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Load return](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75a700&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [low_side_mosfet](../../navigation/functional_block/drive/low_side_mosfet/README.md) / [sparkfun](../../navigation/functional_block/drive/low_side_mosfet/sparkfun/README.md) / [spar_75a700](../../navigation/functional_block/drive/low_side_mosfet/sparkfun/spar_75a700/README.md) | Q1 FDS6630A (unmatched) · [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75a700&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_75a700](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_75a700/README.md) | BH3 OUT+ (unmatched) · BH4 OUT- (unmatched) · BH1 TRIG+ (unmatched) · BH2 TRIG- (unmatched) |
| [B3 · Load supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75a700&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_75a700](../../navigation/functional_block/connector/header/sparkfun/spar_75a700/README.md) | [JP2 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B4 · Trigger](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75a700&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_75a700_b4](../../navigation/functional_block/connector/header/sparkfun/spar_75a700_b4/README.md) | [JP5 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B5 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75a700&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_75a700](../../navigation/functional_block/connector/jst/sparkfun/spar_75a700/README.md) | JP3 JST-PTH (unmatched) |
| [B6 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75a700&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_75a700_b6](../../navigation/functional_block/connector/jst/sparkfun/spar_75a700_b6/README.md) | JP4 JST-PTH (unmatched) |
| [B7 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75a700&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [sparkfun](../../navigation/functional_block/connector/jst/sparkfun/README.md) / [spar_75a700_b7](../../navigation/functional_block/connector/jst/sparkfun/spar_75a700_b7/README.md) | JP1 JST-SMT (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1 positive, JP4 positive and BH3 share V_BATT. Q1 switches OUT- only. Its four drain pads share the return.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 26 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B3) | Load supply | Pin 2 is V_BATT. Pin 1 returns via Q1 and shares BH4. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B4) | Trigger | Pin 2 drives R1 from TRIG+. Pin 1 is GND. |
<!-- catalogue-blocks:end -->

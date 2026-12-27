# Hardware/SparkFun_Mini_GPS_Shield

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

OOMP matched **8 of 13 eligible references (61.5%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C5 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2, J3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICROSD_TINY | MICROSD_TINY | No supported OOMP component family could be inferred. |
| S1 | DPDT | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | GP735 | GP735 | No supported OOMP component family could be inferred. |
| U2 | TXB0108 | UFDFN-20 | No supported OOMP component family could be inferred. |
| U3 | AP2112K-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Mini_GPS_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mini_gps_shield_spark_fun_mini_gps_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gps_shield](../../navigation/board_pattern/gps_shield/README.md) / [uart](../../navigation/board_pattern/gps_shield/uart/README.md) / [sparkfun](../../navigation/board_pattern/gps_shield/uart/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Mini GPS Shield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Communication](#communication-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Level translation](#level-translation-blocks) | [Memory](#memory-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_842db6](../../navigation/functional_block/indicator/activity/sparkfun/spar_842db6/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 470](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · AP2112K-3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_842db6](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_842db6/README.md) | U3 AP2112K-3.3V (unmatched) · [C5 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C6 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Gps](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [gps](../../navigation/functional_block/communication/gps/README.md) / [sparkfun](../../navigation/functional_block/communication/gps/sparkfun/README.md) / [spar_842db6](../../navigation/functional_block/communication/gps/sparkfun/spar_842db6/README.md) | U1 GP735 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Backup supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_842db6](../../navigation/functional_block/connector/header/sparkfun/spar_842db6/README.md) | [J5 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B5 · GPS serial](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_842db6_b5](../../navigation/functional_block/connector/header/sparkfun/spar_842db6_b5/README.md) | [J4 M06NO_SILK_FEMALE_PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B6 · Host digital row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_842db6_b6](../../navigation/functional_block/connector/header/sparkfun/spar_842db6_b6/README.md) | [J2 M12NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |
| [B7 · Card and host row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_842db6_b7](../../navigation/functional_block/connector/header/sparkfun/spar_842db6_b7/README.md) | [J3 M12NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_842db6](../../navigation/functional_block/input/switch/sparkfun/spar_842db6/README.md) | S1 DPDT (unmatched) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Txb0108](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0108](../../navigation/functional_block/level_translation/integrated/txb0108/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/README.md) / [spar_842db6](../../navigation/functional_block/level_translation/integrated/txb0108/sparkfun/spar_842db6/README.md) | U2 TXB0108 (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_842db6](../../navigation/functional_block/memory/removable/sparkfun/spar_842db6/README.md) | J1 MICROSD_TINY (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S1 selects GPS serial between RX/0 and TX/1 or contacts 4 and 5. U2 translates the card and control signals. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 92 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J5](oomp_normalized/presentation/functional_blocks.html#B4) | Backup supply | V_BATT and ground reach the backup branch. |
| [J4](oomp_normalized/presentation/functional_blocks.html#B5) | GPS serial | GPS_RX and GPS_TX share GPS_CTRL, V_BATT and 3.3V. |
| [J2](oomp_normalized/presentation/functional_blocks.html#B6) | Host digital row | RX/0 and TX/1 reach S1 alongside contacts 4 and 5. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B7) | Card and host row | Host contacts 10–13 reach the translated card path. A0–3 share the row. |
<!-- catalogue-blocks:end -->

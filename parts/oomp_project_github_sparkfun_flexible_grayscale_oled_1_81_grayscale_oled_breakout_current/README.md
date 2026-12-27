# Hardware/1.81_Grayscale_OLED_Breakout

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

OOMP matched **16 of 21 eligible references (76.2%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C8 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C10, C11 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2 | 1 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_5600_ohm`](https://oom.lt/electronic_resistor_0603_5600_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 1A/23V/620mV | SOD-323 | Component family was inferred, but package size was not. |
| DS1 | OEL_1.8OEL_Y3B | OEL_1.8_FPC_Y3B | Component family was inferred, but package size was not. |
| L1 | 10uH | INDUCTOR_4.7UH | Component family was inferred, but package size was not. |
| U1 | AP3012 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | TXB0104 | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Flexible_Grayscale_OLED)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [spi](../../navigation/board_pattern/display_breakout/spi/README.md) / [sparkfun](../../navigation/board_pattern/display_breakout/spi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="1.81 Grayscale OLED Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Display](#display-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · OLED boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/boost/sparkfun/README.md) / [spar_a1c558](../../navigation/functional_block/power_supply/switching_converter/boost/sparkfun/spar_a1c558/README.md) | U1 AP3012 (unmatched) · L1 10uH (unmatched) · [D1 1A/23V/620mV](https://oom.lt/electronic_diode_schottky_sod_323) (candidate) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C4 0.1uF/25V](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C6 2.2uF/25V](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [R1 47k](https://oom.lt/electronic_resistor_0603_47000_ohm) · [R2 5.6k](https://oom.lt/electronic_resistor_0603_5600_ohm) |
| [B3 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/README.md) / [spar_2e3b1e](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/sparkfun/spar_2e3b1e/README.md) | [U2 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C8 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C9 2.2uF](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) |
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a1c558](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a1c558/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_a1c558_b9](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_a1c558_b9/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_80ec79/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · OEL_1.8OEL_Y3B](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [sparkfun](../../navigation/functional_block/display/panel/oled/sparkfun/README.md) / [spar_a1c558](../../navigation/functional_block/display/panel/oled/sparkfun/spar_a1c558/README.md) | DS1 OEL_1.8OEL_Y3B (unmatched) · [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_a1c558](../../navigation/functional_block/analog/capacitor/sparkfun/spar_a1c558/README.md) | [C7 2.2uF/25V](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · OLED serial control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_a1c558](../../navigation/functional_block/connector/header/sparkfun/spar_a1c558/README.md) | [J2 CONN_06NO_SILK_NO_POP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Txb0104](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0104/sparkfun/README.md) / [spar_a1c558](../../navigation/functional_block/level_translation/integrated/txb0104/sparkfun/spar_a1c558/README.md) | U3 TXB0104 (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a1c558](../../navigation/functional_block/test/contact/sparkfun/spar_a1c558/README.md) | TP1 TEST-POINT3 (unmatched) |
| [B12 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a1c558_b12](../../navigation/functional_block/test/contact/sparkfun/spar_a1c558_b12/README.md) | TP2 TEST-POINT3 (unmatched) |
| [B13 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a1c558_b13](../../navigation/functional_block/test/contact/sparkfun/spar_a1c558_b13/README.md) | TP3 TEST-POINT3 (unmatched) |
| [B14 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a1c558_b14](../../navigation/functional_block/test/contact/sparkfun/spar_a1c558_b14/README.md) | TP4 TEST-POINT3 (unmatched) |
| [B15 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a1c558_b15](../../navigation/functional_block/test/contact/sparkfun/spar_a1c558_b15/README.md) | TP5 TEST-POINT3 (unmatched) |
| [B16 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_dc4543](../../navigation/functional_block/test/contact/sparkfun/spar_dc4543/README.md) | TP6 TEST-POINT3 (unmatched) |
| [B17 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_a1c558_b17](../../navigation/functional_block/test/contact/sparkfun/spar_a1c558_b17/README.md) | TP7 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 translates SCLK, SDIN, CS and RES. DS1 has 3.3V and 12V rails. C7 and TP5 share VCOMH. The higher rail comes from U1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

17 blocks · 77 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B5) | OLED serial control | SCLK_HIGH and SDIN_HIGH pass U3 together with CS and RES. VIN feeds U1 and U2. |
<!-- catalogue-blocks:end -->

# Hardware/Single_Supply_Logic_Level_Converter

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

OOMP matched **18 of 24 eligible references (75.0%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 83 other references. The PCB contains 79 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_470_pico_farad`](https://oom.lt/electronic_capacitor_0603_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2, JP3 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3, J4 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP7 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_13000_ohm`](https://oom.lt/electronic_resistor_0603_13000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1800000_ohm`](https://oom.lt/electronic_resistor_0603_1800000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_200000_ohm`](https://oom.lt/electronic_resistor_0603_200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| L1 | 2.2µH/±20%/1.5A | INDUCTOR_2.2UH | No supported OOMP component family could be inferred. |
| R1 |   | AXIAL-0.3 | Component family was inferred, but package size was not. |
| U1 | TXB0104 | TSSOP14 | No supported OOMP component family could be inferred. |
| U2 | TPS61200 | QFN-10_PAD | No supported OOMP component family could be inferred. |
| U3 | MIC5205(ADJ) | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Single_Supply_Logic_Level_Converter)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [level_translation](../../navigation/board_pattern/interface/level_translation/README.md) / [sparkfun](../../navigation/board_pattern/interface/level_translation/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Single Supply Logic Level Converter modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Boost supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [tps61200](../../navigation/functional_block/power_supply/switching_converter/boost/tps61200/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/boost/tps61200/sparkfun/README.md) / [spar_5c63b8](../../navigation/functional_block/power_supply/switching_converter/boost/tps61200/sparkfun/spar_5c63b8/README.md) | U2 TPS61200 (unmatched) · L1 2.2µH/±20%/1.5A (unmatched) · [C6 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B2 · Feedback divider](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [sparkfun](../../navigation/functional_block/power_supply/feedback/divider/sparkfun/README.md) / [spar_5c63b8](../../navigation/functional_block/power_supply/feedback/divider/sparkfun/spar_5c63b8/README.md) | [R5 1.8M](https://oom.lt/electronic_resistor_0603_1800000_ohm) · [R6 200k](https://oom.lt/electronic_resistor_0603_200000_ohm) |
| [B3 · VCCA regulator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [adjustable](../../navigation/functional_block/power_supply/linear_regulator/adjustable/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/adjustable/sparkfun/README.md) / [spar_5c63b8](../../navigation/functional_block/power_supply/linear_regulator/adjustable/sparkfun/spar_5c63b8/README.md) | U3 MIC5205(ADJ) (unmatched) · [C7 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) · [R3 13k](https://oom.lt/electronic_resistor_0603_13000_ohm) · R1   (unmatched) · [R2 22k](https://oom.lt/electronic_resistor_0603_22000_ohm) · [C4 470pF](https://oom.lt/electronic_capacitor_0603_470_pico_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_5c63b8](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_5c63b8/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df_b6](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df_b6/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Supply LED](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_5c63b8](../../navigation/functional_block/indicator/status/power/sparkfun/spar_5c63b8/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R4 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5c63b8](../../navigation/functional_block/connector/header/sparkfun/spar_5c63b8/README.md) | [JP3 455-1750-1-ND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B6 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5c63b8_b6](../../navigation/functional_block/connector/header/sparkfun/spar_5c63b8_b6/README.md) | [J3 CONN_01](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5c63b8_b6](../../navigation/functional_block/connector/header/sparkfun/spar_5c63b8_b6/README.md) | [J4 CONN_01](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5c63b8_b8](../../navigation/functional_block/connector/header/sparkfun/spar_5c63b8_b8/README.md) | [J1 CONN_04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B9 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_5c63b8_b9](../../navigation/functional_block/connector/header/sparkfun/spar_5c63b8_b9/README.md) | [J2 CONN_04](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_69fea7](../../navigation/functional_block/connector/header/sparkfun/spar_69fea7/README.md) | [JP7 VIN](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Txb0104](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/txb0104/sparkfun/README.md) / [spar_5c63b8](../../navigation/functional_block/level_translation/integrated/txb0104/sparkfun/spar_5c63b8/README.md) | U1 TXB0104 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 OE is tied to VCCA. U2 makes the 5V rail for VCCB and U3 IN. The adjustable U3 symbol calls pin 4 BP. R1 has no stated value.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 78 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `5V` | control, supply | 8 | B13, B1, B5, B2, B11, B3 | 38.14 |
| `FB` | feedback | 3 | B2, B1 | 5.89 |
| `GND` | return | 24 | B12, B13, B1, B3, B4, B6, B7, B5, B10, B2, B11 | 11.76 |
| `Net-(U2-VAUX)` | supply | 2 | B1 | 1.97 |
| `VCCA` | supply | 9 | B12, B3, B5, B4, B11 | 60.45 |
| `VIN` | control, supply | 7 | B1, B10 | 22.68 |

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

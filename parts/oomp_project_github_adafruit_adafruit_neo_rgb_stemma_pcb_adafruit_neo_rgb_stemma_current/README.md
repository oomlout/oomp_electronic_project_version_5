# Adafruit NeoRGB Stemma Rev B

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

OOMP matched **12 of 22 eligible references (54.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 52 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_2200_ohm`](https://oom.lt/electronic_resistor_0603_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1, U$8 | 2 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| E$1 | — | ADAFRUIT_2.5MM | No supported OOMP component family could be inferred. |
| IC1 | WS2811F | FSOP-8 | No supported OOMP component family could be inferred. |
| IC2 | 74LVC3G14 | VFSOP-8 | No supported OOMP component family could be inferred. |
| IC3 | 74HCT2G34 | SC70-6L | No supported OOMP component family could be inferred. |
| Q1 | AO3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q2 | AO3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| Q3 | AO3406 | SOT23-WIDE | Component family was inferred, but package size was not. |
| R6 | 4.7K Pack | RESPACK_4X0402 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U1 | MIC5225-5.0 | SOT23-5 | No supported OOMP component family could be inferred. |
| X4 | JST PH 3 | JSTPH3 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoRGB-Stemma-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_rgb_stemma_pcb_adafruit_neo_rgb_stemma_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [rgb](../../navigation/board_pattern/lighting/rgb/README.md) / [adafruit](../../navigation/board_pattern/lighting/rgb/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Neo RGB Stemma modules">](oomp_normalized/presentation/module_square.svg)

[Logic](#logic-blocks) | [Configuration](#configuration-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Lighting](#lighting-blocks)

### Logic blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RGB sinks](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [logic](../../navigation/functional_block/logic/README.md) / [inverter](../../navigation/functional_block/logic/inverter/README.md) / [74lvc3g14](../../navigation/functional_block/logic/inverter/74lvc3g14/README.md) / [adafruit](../../navigation/functional_block/logic/inverter/74lvc3g14/adafruit/README.md) / [adaf_d56100](../../navigation/functional_block/logic/inverter/74lvc3g14/adafruit/adaf_d56100/README.md) | IC2 74LVC3G14 (unmatched) · Q1 AO3406 (unmatched) · Q2 AO3406 (unmatched) · Q3 AO3406 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Resistor array](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [adafruit](../../navigation/functional_block/configuration/resistor_network/adafruit/README.md) / [adaf_d56100](../../navigation/functional_block/configuration/resistor_network/adafruit/adaf_d56100/README.md) | R6 4.7K Pack (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_8776b1](../../navigation/functional_block/indicator/status/power/adafruit/adaf_8776b1/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 47K](https://oom.lt/electronic_resistor_0603_47000_ohm) · SJ1 SOLDERJUMPER_CLOSED (unmatched) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [adafruit](../../navigation/functional_block/indicator/activity/adafruit/README.md) / [adaf_d56100](../../navigation/functional_block/indicator/activity/adafruit/adaf_d56100/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R1 2.2K](https://oom.lt/electronic_resistor_0603_2200_ohm) · SJ2 SOLDERJUMPER_CLOSED (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · MIC5225-5.0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_d56100](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_d56100/README.md) | U1 MIC5225-5.0 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_6f4016](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_6f4016/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Pixel control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_8776b1](../../navigation/functional_block/connector/header/adafruit/adaf_8776b1/README.md) | [JP1 0.1" Header](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B7 · Input tap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d56100](../../navigation/functional_block/connector/header/adafruit/adaf_d56100/README.md) | [JP2 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B8 · Data output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_d56100_b8](../../navigation/functional_block/connector/header/adafruit/adaf_d56100_b8/README.md) | [JP3 HEADER-1X1ROUND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B9 · Jst](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [adafruit](../../navigation/functional_block/connector/jst/adafruit/README.md) / [adaf_7e0ec4](../../navigation/functional_block/connector/jst/adafruit/adaf_7e0ec4/README.md) | X4 JST PH 3 (unmatched) |
| [B10 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_d56100](../../navigation/functional_block/connector/terminal/adafruit/adaf_d56100/README.md) | [JP4 5P 2.54mm Terminal](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · 74hct2g34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hct2g34](../../navigation/functional_block/level_translation/integrated/74hct2g34/README.md) / [adafruit](../../navigation/functional_block/level_translation/integrated/74hct2g34/adafruit/README.md) / [adaf_d56100](../../navigation/functional_block/level_translation/integrated/74hct2g34/adafruit/adaf_d56100/README.md) | IC3 74HCT2G34 (unmatched) |

### Lighting blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Ws2811](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d56100&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [lighting](../../navigation/functional_block/lighting/README.md) / [led_driver](../../navigation/functional_block/lighting/led_driver/README.md) / [ws2811](../../navigation/functional_block/lighting/led_driver/ws2811/README.md) / [adafruit](../../navigation/functional_block/lighting/led_driver/ws2811/adafruit/README.md) / [adaf_d56100](../../navigation/functional_block/lighting/led_driver/ws2811/adafruit/adaf_d56100/README.md) | IC1 WS2811F (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

IC3 channel 1 buffers SIGNAL into DIN. Channel 2 is unused. DOUT goes to JP3. R6 pulls up the RGB signals before inversion.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

13 blocks · 75 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B6) | Pixel control | SIGNAL goes to IC3. VIN and GND are shared with X4. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B7) | Input tap | SIGNAL reaches IC3 before the buffer. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Data output | DOUT comes directly from IC1 DO. |

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[IC1](oomp_normalized/presentation/functional_blocks.html#B12)

Input side · IC3.6

Output side · JP3.1
<!-- catalogue-blocks:end -->

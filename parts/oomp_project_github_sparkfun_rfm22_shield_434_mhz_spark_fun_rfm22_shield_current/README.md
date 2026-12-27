# Hardware/SparkFun_RFM22_SHield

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

OOMP matched **13 of 18 eligible references (72.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 29 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0402_470_pico_farad`](https://oom.lt/electronic_capacitor_0402_470_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP2, JP3, JP4, JP5, JP6 | 6 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| S2 | Reset | TACTILE_SWITCH_SMD | No supported OOMP component family could be inferred. |
| U1 | MIC5202-3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | RFM22 | RFM22-XXX-S2 | No supported OOMP component family could be inferred. |
| U3 | 74HC4050 LVL CONVERTER | SO016 | No supported OOMP component family could be inferred. |
| U4 | ARDUINO_SHIELD | DUEMILANOVE_SHIELD_NOHOLES | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RFM22_Shield-434MHz)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio_shield](../../navigation/board_pattern/radio_shield/README.md) / [spi](../../navigation/board_pattern/radio_shield/spi/README.md) / [sparkfun](../../navigation/board_pattern/radio_shield/spi/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun RFM22 SHield modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Communication](#communication-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Level translation](#level-translation-blocks) | [Programming](#programming-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_501c71](../../navigation/functional_block/indicator/status/power/sparkfun/spar_501c71/README.md) | [LED1 Red](https://oom.lt/electronic_led_0603_red) · [R2 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MIC5202-3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5202](../../navigation/functional_block/power_supply/linear_regulator/mic5202/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/mic5202/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/power_supply/linear_regulator/mic5202/sparkfun/spar_87cf11/README.md) | U1 MIC5202-3.3V (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B18 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_c38e76_b7](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_c38e76_b7/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/analog/capacitor/sparkfun/spar_87cf11/README.md) | [C4 470pF](https://oom.lt/electronic_capacitor_0402_470_pico_farad) |
| [B4 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_87cf11/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Communication blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rfm22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [rfm22](../../navigation/functional_block/communication/radio/rfm22/README.md) / [sparkfun](../../navigation/functional_block/communication/radio/rfm22/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/communication/radio/rfm22/sparkfun/spar_87cf11/README.md) | U2 RFM22 (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/configuration/strap/sparkfun/spar_87cf11/README.md) | SJ1 NC (unmatched) |
| [B7 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_87cf11_b7](../../navigation/functional_block/configuration/strap/sparkfun/spar_87cf11_b7/README.md) | SJ3 NC (unmatched) |
| [B8 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_87cf11_b8](../../navigation/functional_block/configuration/strap/sparkfun/spar_87cf11_b8/README.md) | SJ4 NC (unmatched) |
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_87cf11_b9](../../navigation/functional_block/configuration/strap/sparkfun/spar_87cf11_b9/README.md) | SJ2 NO (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Arduino](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [sparkfun](../../navigation/functional_block/connector/arduino/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/connector/arduino/sparkfun/spar_87cf11/README.md) | U4 ARDUINO_SHIELD (unmatched) |
| [B11 · Antenna feed](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/connector/header/sparkfun/spar_87cf11/README.md) | [JP2 Antenna](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B12 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_87cf11_b12](../../navigation/functional_block/connector/header/sparkfun/spar_87cf11_b12/README.md) | [JP1 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B13 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_87cf11_b13](../../navigation/functional_block/connector/header/sparkfun/spar_87cf11_b13/README.md) | [JP3 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B14 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_87cf11_b14](../../navigation/functional_block/connector/header/sparkfun/spar_87cf11_b14/README.md) | [JP4 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B15 · Power rails](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_87cf11_b15](../../navigation/functional_block/connector/header/sparkfun/spar_87cf11_b15/README.md) | [JP5 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B16 · Control contacts](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_87cf11_b16](../../navigation/functional_block/connector/header/sparkfun/spar_87cf11_b16/README.md) | [JP6 M01PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B17 · 74hc4050](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74hc4050](../../navigation/functional_block/level_translation/integrated/74hc4050/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/74hc4050/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/level_translation/integrated/74hc4050/sparkfun/spar_87cf11/README.md) | U3 74HC4050 LVL CONVERTER (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Reset](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [sparkfun](../../navigation/functional_block/programming/reset/sparkfun/README.md) / [spar_87cf11](../../navigation/functional_block/programming/reset/sparkfun/spar_87cf11/README.md) | S2 Reset (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U3 buffers radio inputs. Check SJ1–4 for select, shutdown, GPIO and interrupt routing.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 93 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U4](oomp_normalized/presentation/functional_blocks.html#B10) | Arduino radio interface | 3V-MISO, 5V-MOSI and 5V-SCK serve the radio alongside ARST, VCC and ground. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B11) | Antenna feed | ANT reaches U2 directly. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B12) | Control contacts | 5V-NSEL reaches a selectable radio branch. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B13) | Control contacts | SDN reaches a selectable radio branch. |
| [JP4](oomp_normalized/presentation/functional_blocks.html#B14) | Control contacts | 3V-GPIO2 reaches a selectable radio branch. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B15) | Power rails | Shared contacts on 3.3V. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B16) | Control contacts | 3V-NIRQ reaches a selectable radio branch. |
<!-- catalogue-blocks:end -->

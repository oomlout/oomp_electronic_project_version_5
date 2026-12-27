# Adafruit DC Power BFF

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

OOMP matched **17 of 22 eligible references (77.3%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 59 other references. The PCB contains 58 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5 | 2 | [`electronic_capacitor_0805_22_micro_farad`](https://oom.lt/electronic_capacitor_0805_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP3 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP4, JP5 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$14, U$15, U$17, U$18 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR120 | SOD-123FL | Component family was inferred, but package size was not. |
| IC1 | MPM3610 | MPM3610 | No supported OOMP component family could be inferred. |
| R3 | 18.7K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 18.7K | _0402NO | The exact normalized component is not present in the OOMP parts directory. |
| X1 | 2.1mm Jack | DCJACK_2MM_PTH | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-DC-Power-BFF-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_dc_power_bff_pcb_adafruit_dc_power_bff_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [buck](../../navigation/board_pattern/power_converter/buck/README.md) / [adafruit](../../navigation/board_pattern/power_converter/buck/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit DC Power BFF modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Indicator](#indicator-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Protection](#protection-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Power module](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [mpm3610](../../navigation/functional_block/power_supply/switching_converter/buck/mpm3610/README.md) / [adafruit](../../navigation/functional_block/power_supply/switching_converter/buck/mpm3610/adafruit/README.md) / [adaf_f5aa88](../../navigation/functional_block/power_supply/switching_converter/buck/mpm3610/adafruit/adaf_f5aa88/README.md) | IC1 MPM3610 (unmatched) · [C1 10uF/25V](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C2 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C3 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) · [C4 1uF/25V](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C5 22uF](https://oom.lt/electronic_capacitor_0805_22_micro_farad) |
| [B2 · Feedback](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [feedback](../../navigation/functional_block/power_supply/feedback/README.md) / [divider](../../navigation/functional_block/power_supply/feedback/divider/README.md) / [adafruit](../../navigation/functional_block/power_supply/feedback/divider/adafruit/README.md) / [adaf_f5aa88](../../navigation/functional_block/power_supply/feedback/divider/adafruit/adaf_f5aa88/README.md) | [R2 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R3 18.7K](https://oom.lt/electronic_resistor_0402_18700_ohm) (candidate) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [adafruit](../../navigation/functional_block/indicator/status/power/adafruit/README.md) / [adaf_f5aa88](../../navigation/functional_block/indicator/status/power/adafruit/adaf_f5aa88/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R4 18.7K](https://oom.lt/electronic_resistor_0402_18700_ohm) (candidate) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Enable pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_pullup](../../navigation/functional_block/configuration/enable_pullup/README.md) / [adafruit](../../navigation/functional_block/configuration/enable_pullup/adafruit/README.md) / [adaf_f5aa88](../../navigation/functional_block/configuration/enable_pullup/adafruit/adaf_f5aa88/README.md) | [R1 100K](https://oom.lt/electronic_resistor_0402_100000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Module enable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f5aa88](../../navigation/functional_block/connector/header/adafruit/adaf_f5aa88/README.md) | [JP4 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B6 · Return](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f5aa88_b6](../../navigation/functional_block/connector/header/adafruit/adaf_f5aa88_b6/README.md) | [JP5 HEADER-1X12MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |
| [B7 · Host row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f5aa88_b7](../../navigation/functional_block/connector/header/adafruit/adaf_f5aa88_b7/README.md) | [JP1 HEADER-1X7THICKER](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B8 · Host supply](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_f5aa88_b8](../../navigation/functional_block/connector/header/adafruit/adaf_f5aa88_b8/README.md) | [JP3 HEADER-1X7THICKER](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B9 · Power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [adafruit](../../navigation/functional_block/connector/power/adafruit/README.md) / [adaf_f5aa88](../../navigation/functional_block/connector/power/adafruit/adaf_f5aa88/README.md) | X1 2.1mm Jack (unmatched) |
| [B10 · Terminal](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [adafruit](../../navigation/functional_block/connector/terminal/adafruit/README.md) / [adaf_f5aa88](../../navigation/functional_block/connector/terminal/adafruit/adaf_f5aa88/README.md) | [J1 1X2-3.5MM](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Series diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f5aa88&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [series_diode](../../navigation/functional_block/protection/series_diode/README.md) / [adafruit](../../navigation/functional_block/protection/series_diode/adafruit/README.md) / [adaf_f5aa88](../../navigation/functional_block/protection/series_diode/adafruit/adaf_f5aa88/README.md) | [D1 MBR120](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 and the barrel jack feed D1 before the 12V net. JP3 carries +5V output. Host signal labels without peers do not establish buses.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 59 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP4](oomp_normalized/presentation/functional_blocks.html#B5) | Module enable | EN reaches IC1 and R1 to the post-diode rail. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B6) | Return | GND connects to the input jacks and the module returns. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Host row | A0 to A3, SCL, SDA and TX have no second terminal on this board. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B8) | Host supply | Pin 7 takes +5V from IC1. Pin 6 is GND. RX, SCK, MOSI, MISO and 3.3V have no peer. |
<!-- catalogue-blocks:end -->

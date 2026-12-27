# Hardware/PCM1803A_Breakout-v11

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

OOMP matched **12 of 16 eligible references (75.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7, C8, C12, C14 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C6, C11, C13 | 5 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | 5V_REG | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | 3.3V_REG | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | PCM1803SMD | SSOP20 | No supported OOMP component family could be inferred. |
| U4 | 24.576MHz OSCILLATOR | CRYSTAL-SMD-7.5X5.2-6PIN | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/AD_Stereo_Converter-PCM1803A)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_ad_stereo_converter_pcm1803_a_pcm1803_a_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [sparkfun](../../navigation/board_pattern/audio/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="PCM1803 A Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Audio](#audio-blocks) | [Clock](#clock-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 3.3V_REG](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_47af0e](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_47af0e/README.md) | U2 3.3V_REG (unmatched) |
| [B2 · 5V_REG](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_47af0e_b2](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_47af0e_b2/README.md) | U1 5V_REG (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C2 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B12 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_47af0e](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_47af0e/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_47af0e_b13](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_47af0e_b13/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_47af0e_b14](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_47af0e_b14/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_47af0e](../../navigation/functional_block/analog/capacitor/sparkfun/spar_47af0e/README.md) | [C12 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_47af0e_b4](../../navigation/functional_block/analog/capacitor/sparkfun/spar_47af0e_b4/README.md) | [C14 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B5 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_47af0e_b5](../../navigation/functional_block/analog/capacitor/sparkfun/spar_47af0e_b5/README.md) | [C11 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B6 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_47af0e_b6](../../navigation/functional_block/analog/capacitor/sparkfun/spar_47af0e_b6/README.md) | [C13 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Adc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [adc](../../navigation/functional_block/audio/adc/README.md) / [sparkfun](../../navigation/functional_block/audio/adc/sparkfun/README.md) / [spar_47af0e](../../navigation/functional_block/audio/adc/sparkfun/spar_47af0e/README.md) | U3 PCM1803SMD (unmatched) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Oscillator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [oscillator](../../navigation/functional_block/clock/oscillator/README.md) / [sparkfun](../../navigation/functional_block/clock/oscillator/sparkfun/README.md) / [spar_47af0e](../../navigation/functional_block/clock/oscillator/sparkfun/spar_47af0e/README.md) | U4 24.576MHz OSCILLATOR (unmatched) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_47af0e](../../navigation/functional_block/configuration/strap/sparkfun/spar_47af0e/README.md) | SJ3 SOLDERJUMPERTRACE (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_47af0e](../../navigation/functional_block/connector/header/sparkfun/spar_47af0e/README.md) | [JP2 M06SIP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B11 · Header](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=47af0e&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_47af0e_b11](../../navigation/functional_block/connector/header/sparkfun/spar_47af0e_b11/README.md) | [JP3 M08](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 70 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

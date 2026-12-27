# Hardware/SparkFun_MP3_Breakout-VS1063

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mp3_breakout_vs1063_spark_fun_mp3_breakout_vs1063_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **42 of 51 eligible references (82.4%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 55 footprints. The last render placed 39 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C6 | 3 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| C2, C5, C7, C9, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22 | 14 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C8 | 2 | [`electronic_capacitor_0402_18_pico_farad`](https://oom.lt/electronic_capacitor_0402_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C10, C12, C23, C24 | 4 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP1, JP2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0402_1000000_ohm`](https://oom.lt/electronic_resistor_0402_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4, R5, R10, R11, R14, R15, R16, R17 | 10 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R7 | 1 | [`electronic_resistor_0402_10_ohm`](https://oom.lt/electronic_resistor_0402_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R8 | 1 | [`electronic_resistor_0402_330_ohm`](https://oom.lt/electronic_resistor_0402_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R12, R13 | 2 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C11 | 47nF | 0402-CAP | The exact normalized component is not present in the OOMP parts directory. |
| JP4 | JUMPER-2SMD-NC | SJ_2S | No supported OOMP component family could be inferred. |
| Q1 | 12.288MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| R6 | 20 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 20 | 0402-RES | The exact normalized component is not present in the OOMP parts directory. |
| U1 | 3.3V | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | VS1053 | LQFP-48 | No supported OOMP component family could be inferred. |
| U$2 | 2.8 | SC70 | No supported OOMP component family could be inferred. |
| U$12 | 1.8 | SC70 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MP3_Breakout-VS1063)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_mp3_breakout_vs1063_spark_fun_mp3_breakout_vs1063_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [audio](../../navigation/board_pattern/audio/README.md) / [sparkfun](../../navigation/board_pattern/audio/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun MP3 Breakout VS1063 modules">](oomp_normalized/presentation/module_square.svg)

[Audio](#audio-blocks) | [Clock](#clock-blocks) | [Indicator](#indicator-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Audio blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Audio codec](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [codec](../../navigation/functional_block/audio/codec/README.md) / [sparkfun](../../navigation/functional_block/audio/codec/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/audio/codec/sparkfun/spar_22d015/README.md) | U2 VS1053 (unmatched) · [C9 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [R2 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) · [R5 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B3 · MICP input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input_filter](../../navigation/functional_block/audio/input_filter/README.md) / [sparkfun](../../navigation/functional_block/audio/input_filter/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/audio/input_filter/sparkfun/spar_22d015/README.md) | [R12 470](https://oom.lt/electronic_resistor_0402_470_ohm) · [C24 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B4 · LINEIN input](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [input_filter](../../navigation/functional_block/audio/input_filter/README.md) / [sparkfun](../../navigation/functional_block/audio/input_filter/sparkfun/README.md) / [spar_22d015_b4](../../navigation/functional_block/audio/input_filter/sparkfun/spar_22d015_b4/README.md) | [R13 470](https://oom.lt/electronic_resistor_0402_470_ohm) · [C23 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B5 · Left shunt](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [sparkfun](../../navigation/functional_block/audio/output_filter/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/audio/output_filter/sparkfun/spar_22d015/README.md) | [R9 20](https://oom.lt/electronic_resistor_0402_20_ohm) (candidate) · [C12 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B6 · Right shunt](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [sparkfun](../../navigation/functional_block/audio/output_filter/sparkfun/README.md) / [spar_22d015_b6](../../navigation/functional_block/audio/output_filter/sparkfun/spar_22d015_b6/README.md) | [R6 20](https://oom.lt/electronic_resistor_0402_20_ohm) (candidate) · [C10 10nF](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |
| [B7 · GBUF shunt](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [audio](../../navigation/functional_block/audio/README.md) / [output_filter](../../navigation/functional_block/audio/output_filter/README.md) / [sparkfun](../../navigation/functional_block/audio/output_filter/sparkfun/README.md) / [spar_22d015_b7](../../navigation/functional_block/audio/output_filter/sparkfun/spar_22d015_b7/README.md) | [R7 10](https://oom.lt/electronic_resistor_0402_10_ohm) · [C11 47nF](https://oom.lt/electronic_capacitor_0402_47_nano_farad) (candidate) |

### Clock blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Codec clock](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [sparkfun](../../navigation/functional_block/clock/crystal/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/clock/crystal/sparkfun/spar_22d015/README.md) | Q1 12.288MHz (unmatched) · [C3 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) · [C8 18pF](https://oom.lt/electronic_capacitor_0402_18_pico_farad) · [R1 1M](https://oom.lt/electronic_resistor_0402_1000000_ohm) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/indicator/status/power/sparkfun/spar_22d015/README.md) | [LED1 Power](https://oom.lt/electronic_led_0603) · [R8 330](https://oom.lt/electronic_resistor_0402_330_ohm) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · 1.8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_22d015/README.md) | U$12 1.8 (unmatched) |
| [B10 · 2.8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_22d015_b10](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_22d015_b10/README.md) | U$2 2.8 (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B11 · 3.3V](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [sparkfun](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/README.md) / [spar_22d015_b11](../../navigation/functional_block/power_supply/linear_regulator/sparkfun/spar_22d015_b11/README.md) | U1 3.3V (unmatched) |
| [B35 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_22d015/README.md) | [C17 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B36 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_22d015_b36](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_22d015_b36/README.md) | [C18 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B37 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_22d015_b37](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_22d015_b37/README.md) | [C19 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B13 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b13](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b13/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B14 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b14](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b14/README.md) | [C13 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B15 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b15](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b15/README.md) | [C14 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b16](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b16/README.md) | [C15 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B17 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b17](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b17/README.md) | [C16 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B18 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b18](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b18/README.md) | [C20 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B19 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b19](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b19/README.md) | [C21 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B20 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b20](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b20/README.md) | [C22 100nF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
| [B21 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b21](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b21/README.md) | [C4 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B22 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_22d015_b22](../../navigation/functional_block/analog/capacitor/sparkfun/spar_22d015_b22/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |
| [B23 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_22d015/README.md) | [R10 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B24 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_22d015_b24](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_22d015_b24/README.md) | [R11 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B25 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_22d015_b25](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_22d015_b25/README.md) | [R14 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B26 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_22d015_b26](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_22d015_b26/README.md) | [R15 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B27 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_22d015_b27](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_22d015_b27/README.md) | [R16 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B28 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_22d015_b28](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_22d015_b28/README.md) | [R17 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B29 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_22d015_b29](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_22d015_b29/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |
| [B30 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_22d015_b30](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_22d015_b30/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B31 · Ground link](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [ground_link](../../navigation/functional_block/configuration/ground_link/README.md) / [sparkfun](../../navigation/functional_block/configuration/ground_link/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/configuration/ground_link/sparkfun/spar_22d015/README.md) | JP4 JUMPER-2SMD-NC (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B32 · Line input and I/O](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_22d015](../../navigation/functional_block/connector/header/sparkfun/spar_22d015/README.md) | [JP3 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |
| [B33 · Codec control](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_22d015_b33](../../navigation/functional_block/connector/header/sparkfun/spar_22d015_b33/README.md) | [JP1 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
| [B34 · SPI and outputs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22d015&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_22d015_b34](../../navigation/functional_block/connector/header/sparkfun/spar_22d015_b34/README.md) | [JP2 M10"](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

VS1063 project. U2 uses VS1053 on a VS1033 symbol. JP4 can link AGND and GND. Separate regulators serve AVDD, CVDD and IOVDD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

37 blocks · 178 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the fitted codec and pinout. Project VS1063, U2 value VS1053, symbol VS1033.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B32) | Line input and I/O | LINEIN feeds R13. VCO and GPIO4 to GPIO7 reach U2. AGND can link to GND via JP4. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B33) | Codec control | U2 RX, TX, DREQ, BSYNC, RESET and GPIO2/3. MICN is direct and MICP feeds R12. |
| [JP2](oomp_normalized/presentation/functional_blocks.html#B34) | SPI and outputs | CS, SCLK, SI and SO reach U2. LEFT, RIGHT and GBUF also feed RC branches. GPIO0 and GPIO1 have pulls to GND. |
<!-- catalogue-blocks:end -->

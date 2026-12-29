# Adafruit NeoPixel JST SH Breakout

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

OOMP matched **7 of 7 eligible references (100.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 15 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED2 | 1 | [`electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w`](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_47_ohm`](https://oom.lt/electronic_resistor_0402_47_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0402_22_ohm`](https://oom.lt/electronic_resistor_0402_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| X1, X2 | 2 | [`electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_3_pin_jst_sm03b_srss_tb`](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_3_pin_jst_sm03b_srss_tb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-NeoPixel-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbeecc) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_neo_pixel_breakout_pcb_adafruit_neo_pixel_jst_sh_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) / [example_0034](../board_pattern_lighting_addressable_led/example/example_0034/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit Neo Pixel JST SH Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Addressable LED](#circuit-1) | [Power and data · JST SH](#circuit-2)

<a name="circuit-1"></a>
### Addressable LED · LED2 · WS2812B_5050N

The LED receives colour and brightness data through its control input.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Addressable LED · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbeecc&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [example_0090](../functional_block_indicator_addressable_led/example/example_0090/README.md) | [LED2 WS2812B_5050N](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) · [R3 22](https://oom.lt/electronic_resistor_0402_22_ohm) · [R2 22](https://oom.lt/electronic_resistor_0402_22_ohm) · [R1 47](https://oom.lt/electronic_resistor_0402_47_ohm) · [C1 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Power and data · JST SH · 2 × 3 pads · 1 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Power and data · JST SH · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbeecc&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0079](../functional_block_connector_jst/example/example_0079/README.md)<br>X1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [sh](../../navigation/functional_block/connector/power_and_data/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/power_and_data/jst/sh/1_mm/README.md) | [X1 JST SH 3P](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_3_pin_jst_sm03b_srss_tb) |
| [B3 · Power and data · JST SH · X2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbeecc&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0080](../functional_block_connector_jst/example/example_0080/README.md)<br>X2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [jst](../../navigation/functional_block/connector/power_and_data/jst/README.md) / [sh](../../navigation/functional_block/connector/power_and_data/jst/sh/README.md) / [1_mm](../../navigation/functional_block/connector/power_and_data/jst/sh/1_mm/README.md) | [X2 JST SH 3P](https://oom.lt/electronic_connector_jst_sh_1_mm_pitch_surface_mount_right_angle_3_pin_jst_sm03b_srss_tb) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

X1.1 is IN and X2.1 OUT. R1 is 47 ohms in the LED2 supply branch, distinct from both signal resistors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 22 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED2](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · R3.1 (22, other side X1.1)

Output side · R2.1 (22, other side X2.1)
<!-- catalogue-blocks:end -->

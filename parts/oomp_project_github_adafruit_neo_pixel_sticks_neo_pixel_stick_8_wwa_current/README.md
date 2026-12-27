# NeoPixel Stick 8 WWA rev D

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

OOMP matched **18 of 20 eligible references (90.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 35 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7 | 7 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2, LED3, LED4, LED5, LED6, LED7, LED8 | 8 | [`electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w`](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$3 | 2 | [`mechanical_mounting_hole_2_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | 1X4SMT | 1X4-SMT | Component family was inferred, but package size was not. |
| CN2 | 1X4SMT | 1X4-SMT | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/NeoPixel-Sticks)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_neo_pixel_sticks_neo_pixel_stick_8_wwa_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [lighting](../../navigation/board_pattern/lighting/README.md) / [addressable_led](../../navigation/board_pattern/lighting/addressable_led/README.md) / [adafruit](../../navigation/board_pattern/lighting/addressable_led/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Neo Pixel Stick 8 WWA modules">](oomp_normalized/presentation/module_square.svg)

[Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Power supply](#power-supply-blocks)

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Pixel chain](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [addressable_led](../../navigation/functional_block/indicator/addressable_led/README.md) / [adafruit](../../navigation/functional_block/indicator/addressable_led/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/indicator/addressable_led/adafruit/adaf_789acf/README.md) | [LED1 SKC6812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) (candidate) · [LED2 SKC6812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) (candidate) · [LED3 SKC6812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) (candidate) · [LED4 SKC6812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) (candidate) · [LED5 SKC6812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) (candidate) · [LED6 SKC6812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) (candidate) · [LED7 SKC6812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) (candidate) · [LED8 SKC6812](https://oom.lt/electronic_led_5050_rgb_ws2812b_worldsemi_ws2812b_b_w) (candidate) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_789acf/README.md) | [R1 470 ohm](https://oom.lt/electronic_resistor_0603_470_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Pad row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [pad_row](../../navigation/functional_block/connector/pad_row/README.md) / [adafruit](../../navigation/functional_block/connector/pad_row/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/connector/pad_row/adafruit/adaf_789acf/README.md) | CN1 1X4SMT (unmatched) |
| [B4 · Pad row](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [pad_row](../../navigation/functional_block/connector/pad_row/README.md) / [adafruit](../../navigation/functional_block/connector/pad_row/adafruit/README.md) / [adaf_789acf_b4](../../navigation/functional_block/connector/pad_row/adafruit/adaf_789acf_b4/README.md) | CN2 1X4SMT (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_789acf/README.md) | [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B6 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_789acf/README.md) | [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B7 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_789acf/README.md) | [C3 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B8 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_789acf/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B9 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_789acf/README.md) | [C5 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B10 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_789acf/README.md) | [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=789acf&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_789acf](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_789acf/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

8 pixels have successive DO to DI connections. SKC6812 values and WWA title conflict with RGB candidates. CN2 feeds R1. CN1 returns data.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 56 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Pixel data path

Order follows directly connected data output and input pins. Branches and intervening parts split the sequence.

[LED1](oomp_normalized/presentation/functional_blocks.html#B1) → [LED2](oomp_normalized/presentation/functional_blocks.html#B1) → [LED3](oomp_normalized/presentation/functional_blocks.html#B1) → [LED4](oomp_normalized/presentation/functional_blocks.html#B1) → [LED5](oomp_normalized/presentation/functional_blocks.html#B1) → [LED6](oomp_normalized/presentation/functional_blocks.html#B1) → [LED7](oomp_normalized/presentation/functional_blocks.html#B1) → [LED8](oomp_normalized/presentation/functional_blocks.html#B1)

Input side · R1.2 (470 ohm, other side CN2.3)

Output side · CN1.2
<!-- catalogue-blocks:end -->

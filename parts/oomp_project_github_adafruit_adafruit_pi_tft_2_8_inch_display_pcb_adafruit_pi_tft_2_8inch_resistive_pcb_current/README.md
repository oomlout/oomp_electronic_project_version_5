# Adafruit PiTFT 2.8inch Resistive PCB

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

OOMP matched **19 of 30 eligible references (63.3%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable. The match total includes 3 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R9 | 2 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7, R8 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$15, U$16, U$17 | 3 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| IC4 | MIC5225-3.3 | SOT23-5L | No supported OOMP component family could be inferred. |
| IC5 | AXP803 | SOT23 | No supported OOMP component family could be inferred. |
| JP1 | HEADER-2X13 | 2X13 | Component family was inferred, but package size was not. |
| Q1 | MMBT2222 | SOT23-BEC | Component family was inferred, but package size was not. |
| SW1 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW2 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW3 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| SW4 | SWITCH_PUSHBUTTONEVQ-PE | TACT_PANA-EVQ | No supported OOMP component family could be inferred. |
| U2 | STMPE610 | QFN16_3MM | No supported OOMP component family could be inferred. |
| U$2 | DISP_LCD_1.28IN_240X320_50PIN | TFT_2.83IN_240X320_50PIN | No supported OOMP component family could be inferred. |
| U$3 | RASPBERRYPI_B_MODELB_V2 | RASPBERRYPIV2_SHIELD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-PiTFT-2.8-inch-Display-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_pi_tft_2_8_inch_display_pcb_adafruit_pi_tft_2_8inch_resistive_pcb_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_shield](../../navigation/board_pattern/display_shield/README.md) / [raspberry_pi](../../navigation/board_pattern/display_shield/raspberry_pi/README.md) / [adafruit](../../navigation/board_pattern/display_shield/raspberry_pi/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit Pi TFT 2.8inch Resistive PCB modules">](oomp_normalized/presentation/module_square.svg)

[Programming](#programming-blocks) | [Drive](#drive-blocks) | [Display](#display-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks)

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Reset monitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [adafruit](../../navigation/functional_block/programming/reset/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/programming/reset/adafruit/adaf_6d2da6/README.md) | IC5 AXP803 (unmatched) · [R6 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · TFT light switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/drive/backlight/adafruit/adaf_6d2da6/README.md) | Q1 MMBT2222 (unmatched) · [R5 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) · [R9 1K](https://oom.lt/electronic_resistor_0805_1000_ohm) |
| [B4 · 100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [adafruit](../../navigation/functional_block/drive/series_resistor/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/drive/series_resistor/adafruit/adaf_6d2da6/README.md) | [R1 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B5 · 100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [adafruit](../../navigation/functional_block/drive/series_resistor/adafruit/README.md) / [adaf_6d2da6_b5](../../navigation/functional_block/drive/series_resistor/adafruit/adaf_6d2da6_b5/README.md) | [R2 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B6 · 100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [adafruit](../../navigation/functional_block/drive/series_resistor/adafruit/README.md) / [adaf_6d2da6_b6](../../navigation/functional_block/drive/series_resistor/adafruit/adaf_6d2da6_b6/README.md) | [R3 100](https://oom.lt/electronic_resistor_0805_100_ohm) |
| [B7 · 100](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [series_resistor](../../navigation/functional_block/drive/series_resistor/README.md) / [adafruit](../../navigation/functional_block/drive/series_resistor/adafruit/README.md) / [adaf_6d2da6_b7](../../navigation/functional_block/drive/series_resistor/adafruit/adaf_6d2da6_b7/README.md) | [R4 100](https://oom.lt/electronic_resistor_0805_100_ohm) |

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · LCD panel 240 x 320](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [adafruit](../../navigation/functional_block/display/panel/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/display/panel/adafruit/adaf_6d2da6/README.md) | U$2 DISP_LCD_1.28IN_240X320_50PIN (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · MIC5225-3.3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_6d2da6/README.md) | IC4 MIC5225-3.3 (unmatched) · [C1 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) · [C5 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B20 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fa8031/README.md) | [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B21 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fa8031/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |
| [B22 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_fa8031](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_fa8031/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6d2da6/README.md) | [R7 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B10 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [adafruit](../../navigation/functional_block/analog/rail_bias/adafruit/README.md) / [adaf_6d2da6_b10](../../navigation/functional_block/analog/rail_bias/adafruit/adaf_6d2da6_b10/README.md) | [R8 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |
| [B11 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_6d2da6/README.md) | [R10 22](https://oom.lt/electronic_resistor_0805_22_ohm) |
| [B12 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_6d2da6_b12](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_6d2da6_b12/README.md) | [R11 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Pi display and GPIO](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/connector/header/adafruit/adaf_6d2da6/README.md) | JP1 HEADER-2X13 (unmatched) |
| [B14 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [raspberry_pi](../../navigation/functional_block/connector/raspberry_pi/README.md) / [adafruit](../../navigation/functional_block/connector/raspberry_pi/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/connector/raspberry_pi/adafruit/adaf_6d2da6/README.md) | U$3 RASPBERRYPI_B_MODELB_V2 (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/input/switch/adafruit/adaf_6d2da6/README.md) | SW1 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B16 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6d2da6_b16](../../navigation/functional_block/input/switch/adafruit/adaf_6d2da6_b16/README.md) | SW2 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B17 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6d2da6_b17](../../navigation/functional_block/input/switch/adafruit/adaf_6d2da6_b17/README.md) | SW3 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B18 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [adafruit](../../navigation/functional_block/input/switch/adafruit/README.md) / [adaf_6d2da6_b18](../../navigation/functional_block/input/switch/adafruit/adaf_6d2da6_b18/README.md) | SW4 SWITCH_PUSHBUTTONEVQ-PE (unmatched) |
| [B19 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2da6&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [adafruit](../../navigation/functional_block/input/touch/adafruit/README.md) / [adaf_6d2da6](../../navigation/functional_block/input/touch/adafruit/adaf_6d2da6/README.md) | U2 STMPE610 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 and the display share clock and data through R10 and R11 with separate selects. U2 GPIO2 drives Q1 via R5. The panel symbol reads 1.28in despite the project title. Verify panel variant.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

22 blocks · 169 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B13) | Pi display and GPIO | TFT_CS and RT_CS select SPI devices. Host SCL, SDA, RXD and TXD pass through alongside button GPIOs. |
<!-- catalogue-blocks:end -->

# Adafruit 40pin TFT friend

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_40_pin_tft_friend_adafruit_40pin_tft_friend_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 24 eligible references (66.7%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 31 footprints. The last render placed 15 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| BLUE0, GREEN0 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_8_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C8 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C6, C7 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| CONTROL0, JP1 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R4, R7 | 3 | [`electronic_resistor_0805_12_ohm`](https://oom.lt/electronic_resistor_0805_12_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| TOUCH0 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$7 | 1 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MM3Z24VT1G | SMADIODE | Component family was inferred, but package size was not. |
| D2 | MBR0540 | SOD-123 | Component family was inferred, but package size was not. |
| J1 | 40PINFPC4-1734839-0M | 4-1734839-0 | No supported OOMP component family could be inferred. |
| L1 | 6.8uH power L CID 2276 | INDUCTOR_5X5MM_NR5040_NOTHERMALS | No supported OOMP component family could be inferred. |
| R2 | 6Ω | _0805MP | The exact normalized component is not present in the OOMP parts directory. |
| RED0 | PINHD-1X8BIG | 1X08-BIG | PCB pad count or mounting type conflicts with the inferred part. |
| U2 | MIC5225-3.3v | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | FAN5333BSX | SOT23-5@1 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-40-pin-TFT-Friend)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_40_pin_tft_friend_adafruit_40pin_tft_friend_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_adapter](../../navigation/board_pattern/display_adapter/README.md) / [parallel](../../navigation/board_pattern/display_adapter/parallel/README.md) / [adafruit](../../navigation/board_pattern/display_adapter/parallel/adafruit/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Adafruit 40pin TFT friend modules">](oomp_normalized/presentation/module_square.svg)

[Drive](#drive-blocks) | [Power supply](#power-supply-blocks) | [Analog](#analog-blocks) | [Connector](#connector-blocks)

### Drive blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Backlight boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [backlight](../../navigation/functional_block/drive/backlight/README.md) / [adafruit](../../navigation/functional_block/drive/backlight/adafruit/README.md) / [adaf_5a22eb](../../navigation/functional_block/drive/backlight/adafruit/adaf_5a22eb/README.md) | U3 FAN5333BSX (unmatched) · L1 6.8uH power L CID 2276 (unmatched) · D1 MM3Z24VT1G (unmatched) · [D2 MBR0540](https://oom.lt/electronic_diode_schottky_sod_123) (candidate) · [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R7 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C8 1uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [R2 6Ω](https://oom.lt/electronic_resistor_0805_6_ohm) (candidate) · [R3 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) · [R4 12Ω](https://oom.lt/electronic_resistor_0805_12_ohm) · SJ1 +50mA (unmatched) · SJ2 +25mA (unmatched) · SJ3 +100mA (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MIC5225-3.3v](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5225](../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) / [adafruit](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/README.md) / [adaf_5a22eb](../../navigation/functional_block/power_supply/linear_regulator/mic5225/adafruit/adaf_5a22eb/README.md) | U2 MIC5225-3.3v (unmatched) · [C6 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [adafruit](../../navigation/functional_block/power_supply/bypass/adafruit/README.md) / [adaf_5a22eb](../../navigation/functional_block/power_supply/bypass/adafruit/adaf_5a22eb/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Series resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [series_resistor](../../navigation/functional_block/analog/series_resistor/README.md) / [adafruit](../../navigation/functional_block/analog/series_resistor/adafruit/README.md) / [adaf_5a22eb](../../navigation/functional_block/analog/series_resistor/adafruit/adaf_5a22eb/README.md) | [R5 22](https://oom.lt/electronic_resistor_0805_22_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Flex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [adafruit](../../navigation/functional_block/connector/flex/adafruit/README.md) / [adaf_5a22eb](../../navigation/functional_block/connector/flex/adafruit/adaf_5a22eb/README.md) | J1 40PINFPCM4-1734839-0 (unmatched) |
| [B5 · Touch electrodes](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5a22eb](../../navigation/functional_block/connector/header/adafruit/adaf_5a22eb/README.md) | [TOUCH0 1X4-BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
| [B6 · RGB timing](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5a22eb_b6](../../navigation/functional_block/connector/header/adafruit/adaf_5a22eb_b6/README.md) | [CONTROL0 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B7 · Panel and backlight power](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5a22eb_b7](../../navigation/functional_block/connector/header/adafruit/adaf_5a22eb_b7/README.md) | [JP1 PINHD-1X6B](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_6_pin) |
| [B8 · Blue data](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5a22eb_b8](../../navigation/functional_block/connector/header/adafruit/adaf_5a22eb_b8/README.md) | [BLUE0 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B9 · Green data](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5a22eb_b9](../../navigation/functional_block/connector/header/adafruit/adaf_5a22eb_b9/README.md) | [GREEN0 PINHD-1X8BIG](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_8_pin) |
| [B10 · Red data](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a22eb&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [adafruit](../../navigation/functional_block/connector/header/adafruit/README.md) / [adaf_5a22eb_b10](../../navigation/functional_block/connector/header/adafruit/adaf_5a22eb_b10/README.md) | RED0 PINHD-1X8BIG (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 routes RGB888 and sync directly. R5 is in series with CLK. SJ1 to SJ3 select extra LEDK return resistors. U3 uses a FAN5331 symbol and FAN5333BSX value.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 124 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [TOUCH0](oomp_normalized/presentation/functional_blocks.html#B5) | Touch electrodes | XL, XR, YD and YU reach J1 directly. |
| [CONTROL0](oomp_normalized/presentation/functional_blocks.html#B6) | RGB timing | DE, HSYNC, VSYNC and ON/OFF reach J1 directly. Pin 5 reaches CLK through R5. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B7) | Panel and backlight power | VIN feeds U2 and U3. PWM controls U3. +3V3, +24V, LEDK and GND also reach this row. |
| [BLUE0](oomp_normalized/presentation/functional_blocks.html#B8) | Blue data | B0 to B7 connect directly to the eight blue contacts of J1. |
| [GREEN0](oomp_normalized/presentation/functional_blocks.html#B9) | Green data | G0 to G7 connect directly to the eight green contacts of J1. |
| [RED0](oomp_normalized/presentation/functional_blocks.html#B10) | Red data | R0 to R7 connect directly to the eight red contacts of J1. |
<!-- catalogue-blocks:end -->

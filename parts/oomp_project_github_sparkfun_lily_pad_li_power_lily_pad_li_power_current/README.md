# Hardware/LilyPad_LiPower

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

OOMP matched **4 of 12 eligible references (33.3%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 14 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1 | 1 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C10 | 47uF | EIA3528-21 | Component family was inferred, but package size was not. |
| D1 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| D2 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| JP1 | LiPo | JST-2-SMD | No supported OOMP component family could be inferred. |
| L1 | 22uH | CR54 | Component family was inferred, but package size was not. |
| S1 | AYZ0202 | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | NCP1400-5V | SOT23-5 | No supported OOMP component family could be inferred. |
| UNK100MA0 | PTC | PTC-1206 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_LiPower)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_li_power_lily_pad_li_power_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [boost](../../navigation/board_pattern/power_converter/boost/README.md) / [sparkfun](../../navigation/board_pattern/power_converter/boost/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lily Pad Li Power modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Protection](#protection-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · 5V boost](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [ncp1400](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1400/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1400/sparkfun/README.md) / [spar_eefb8e](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1400/sparkfun/spar_eefb8e/README.md) | U1 NCP1400-5V (unmatched) · L1 22uH (unmatched) · D2 MBRA140 (unmatched) · [C11 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C10 47uF (unmatched) |
| [B5 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_eefb8e](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_eefb8e/README.md) | S1 AYZ0202 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_eefb8e](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_eefb8e/README.md) | U$1 SEWTAP10 (unmatched) · U$2 SEWTAP10 (unmatched) · U$3 SEWTAP10 (unmatched) · U$4 SEWTAP10 (unmatched) · U$5 SEWTAP10 (unmatched) |
| [B4 · Battery](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [sparkfun](../../navigation/functional_block/connector/battery/sparkfun/README.md) / [spar_eefb8e](../../navigation/functional_block/connector/battery/sparkfun/spar_eefb8e/README.md) | JP1 LiPo (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_eefb8e](../../navigation/functional_block/indicator/activity/sparkfun/spar_eefb8e/README.md) | [LED1 Red](https://oom.lt/electronic_led_1206_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_eefb8e](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_eefb8e/README.md) | UNK100MA0 PTC (unmatched) |
| [B7 · Series diode](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eefb8e&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [series_diode](../../navigation/functional_block/protection/series_diode/README.md) / [sparkfun](../../navigation/functional_block/protection/series_diode/sparkfun/README.md) / [spar_eefb8e](../../navigation/functional_block/protection/series_diode/sparkfun/spar_eefb8e/README.md) | D1 MBRA140 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

D1 points from C to JP1 positive. S1 feeds B and L1. PTC 100MA becomes UNK100MA0 between boost output and +.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 36 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

# Hardware/Lilypad_Power_Supply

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

OOMP matched **4 of 11 eligible references (36.4%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 17 footprints. Assembly placement coverage is unavailable.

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
| BAT1 | AAA | BATTERY-AAA | No supported OOMP component family could be inferred. |
| C10 | 68uF | EIA3528-21 | Component family was inferred, but package size was not. |
| D2 | MBRA140 | SMA-DIODE | Component family was inferred, but package size was not. |
| F1 | PTC 5V/500mA | PTC-1206 | No supported OOMP component family could be inferred. |
| L1 | 47uH | CR54 | Component family was inferred, but package size was not. |
| S1 | AYZ0202 | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | NCP1402-5V | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyPad_Power_Supply)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_pad_power_supply_lilypad_power_supply_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power_converter](../../navigation/board_pattern/power_converter/README.md) / [boost](../../navigation/board_pattern/power_converter/boost/README.md) / [sparkfun](../../navigation/board_pattern/power_converter/boost/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Lilypad Power Supply modules">](oomp_normalized/presentation/module_square.svg)

[Power supply](#power-supply-blocks) | [Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Battery](#battery-blocks) | [Protection](#protection-blocks) | [Test](#test-blocks)

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · NCP1402](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [boost](../../navigation/functional_block/power_supply/switching_converter/boost/README.md) / [ncp1402](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1402/README.md) / [sparkfun](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1402/sparkfun/README.md) / [spar_f4f58b](../../navigation/functional_block/power_supply/switching_converter/boost/ncp1402/sparkfun/spar_f4f58b/README.md) | U1 NCP1402-5V (unmatched) · L1 47uH (unmatched) · D2 MBRA140 (unmatched) · [C11 10uF](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · C10 68uF (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Load switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [load_switch](../../navigation/functional_block/power_supply/load_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/load_switch/sparkfun/README.md) / [spar_f4f58b](../../navigation/functional_block/power_supply/load_switch/sparkfun/spar_f4f58b/README.md) | S1 AYZ0202 (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_f4f58b](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_f4f58b/README.md) | U$1 SEWTAP10 (unmatched) · U$2 SEWTAP10 (unmatched) · U$4 SEWTAP10 (unmatched) · U$5 SEWTAP10 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_f4f58b](../../navigation/functional_block/indicator/status/power/sparkfun/spar_f4f58b/README.md) | [LED1 Red](https://oom.lt/electronic_led_1206_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Holder](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [holder](../../navigation/functional_block/battery/holder/README.md) / [sparkfun](../../navigation/functional_block/battery/holder/sparkfun/README.md) / [spar_f4f58b](../../navigation/functional_block/battery/holder/sparkfun/spar_f4f58b/README.md) | BAT1 AAA (unmatched) |

### Protection blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Overcurrent](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [overcurrent](../../navigation/functional_block/protection/overcurrent/README.md) / [sparkfun](../../navigation/functional_block/protection/overcurrent/sparkfun/README.md) / [spar_f4f58b](../../navigation/functional_block/protection/overcurrent/sparkfun/spar_f4f58b/README.md) | F1 PTC 5V/500mA (unmatched) |

### Test blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Contact](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4f58b&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [sparkfun](../../navigation/functional_block/test/contact/sparkfun/README.md) / [spar_f4f58b](../../navigation/functional_block/test/contact/sparkfun/spar_f4f58b/README.md) | TP1 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

BAT1 PWR@1 reaches S1 and TP1. GND@1 returns to ground. S1 feeds RAW. EN joins OUT. F1 feeds U$1 after LED1. The v18 revision explicitly replaces NCP1400 and 22uH with NCP1402 and 47uH despite old markings.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 34 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `+` | polarity | 2 | B6, B2 | 4.21 |
| `5V` | control, supply | 7 | B1, B6, B3 | 24.26 |
| `BATT-INPUT` | supply | 4 | B4, B5, B7 | 38.31 |
| `GND` | return | 9 | B4, B1, B3, B2 | 83.99 |
| `Net-(L1-1)` | switch_node | 3 | B1 | 6.37 |
| `RAW` | supply | 4 | B1, B5 | 28.65 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->

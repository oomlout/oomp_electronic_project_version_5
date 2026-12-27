# Hardware/SparkFun_ProtoSnap-LilyTwinkle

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

OOMP matched **10 of 13 eligible references (76.9%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 125 other references. The PCB contains 134 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED1, LED2, LED3, LED4 | 4 | [`electronic_led_1206_white`](https://oom.lt/electronic_led_1206_white) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT1 | BATTERY20MM_4LEGS | BATTCON_20MM_4LEGS | No supported OOMP component family could be inferred. |
| S1 | SWITCH-SPDTSMD | AYZ0202 | No supported OOMP component family could be inferred. |
| U1 | ATTINY85 | SO08-EIAJ | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/LilyTwinkle_ProtoSnap)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_lily_twinkle_proto_snap_spark_fun_proto_snap_lily_twinkle_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [wearable](../../navigation/board_pattern/wearable/README.md) / [indicator](../../navigation/board_pattern/wearable/indicator/README.md) / [sparkfun](../../navigation/board_pattern/wearable/indicator/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Proto Snap Lily Twinkle modules">](oomp_normalized/presentation/module_square.svg)

[Connector](#connector-blocks) | [Indicator](#indicator-blocks) | [Controller](#controller-blocks) | [Battery](#battery-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Sew tabs](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [sew_tab](../../navigation/functional_block/connector/sew_tab/README.md) / [sparkfun](../../navigation/functional_block/connector/sew_tab/sparkfun/README.md) / [spar_c6a3c4](../../navigation/functional_block/connector/sew_tab/sparkfun/spar_c6a3c4/README.md) | B1+0 SEWTAP6 (unmatched) · B1-0 SEWTAP6 (unmatched) · B2+0 SEWTAP6 (unmatched) · B2-0 SEWTAP6 (unmatched) · UNK1_U$2 SEWTAP6 (unmatched) · UNK1_U$3 SEWTAP6 (unmatched) · UNK1_U$4 SEWTAP6 (unmatched) · UNK1_U$5 SEWTAP6 (unmatched) · UNK1_U$6 SEWTAP6 (unmatched) · UNK1_U$7 SEWTAP6 (unmatched) · UNK3_LED+0 SEWTAP6 (unmatched) · UNK3_LED-0 SEWTAP6 (unmatched) · UNK4_LED+0 SEWTAP6 (unmatched) · UNK4_LED-0 SEWTAP6 (unmatched) · UNK5_LED+0 SEWTAP6 (unmatched) · UNK5_LED-0 SEWTAP6 (unmatched) · UNK6_LED+0 SEWTAP6 (unmatched) · UNK6_LED-0 SEWTAP6 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c6a3c4](../../navigation/functional_block/indicator/activity/sparkfun/spar_c6a3c4/README.md) | [LED1 White](https://oom.lt/electronic_led_1206_white) · [R1 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B3 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c6a3c4_b3](../../navigation/functional_block/indicator/activity/sparkfun/spar_c6a3c4_b3/README.md) | [LED2 White](https://oom.lt/electronic_led_1206_white) · [R2 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B4 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c6a3c4_b4](../../navigation/functional_block/indicator/activity/sparkfun/spar_c6a3c4_b4/README.md) | [LED3 White](https://oom.lt/electronic_led_1206_white) · [R3 100](https://oom.lt/electronic_resistor_0603_100_ohm) |
| [B5 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_c6a3c4_b5](../../navigation/functional_block/indicator/activity/sparkfun/spar_c6a3c4_b5/README.md) | [LED4 White](https://oom.lt/electronic_led_1206_white) · [R4 100](https://oom.lt/electronic_resistor_0603_100_ohm) |

### Controller blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · ATTINY85](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [attiny85](../../navigation/functional_block/controller/microcontroller/attiny85/README.md) / [sparkfun](../../navigation/functional_block/controller/microcontroller/attiny85/sparkfun/README.md) / [spar_c6a3c4](../../navigation/functional_block/controller/microcontroller/attiny85/sparkfun/spar_c6a3c4/README.md) | U1 ATTINY85 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |

### Battery blocks

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Coin cell](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [battery](../../navigation/functional_block/battery/README.md) / [coin_cell](../../navigation/functional_block/battery/coin_cell/README.md) / [sparkfun](../../navigation/functional_block/battery/coin_cell/sparkfun/README.md) / [spar_c6a3c4](../../navigation/functional_block/battery/coin_cell/sparkfun/spar_c6a3c4/README.md) | BAT1 BATTERY20MM_4LEGS (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Input switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input_switch](../../navigation/functional_block/power_supply/input_switch/README.md) / [sparkfun](../../navigation/functional_block/power_supply/input_switch/sparkfun/README.md) / [spar_c6a3c4](../../navigation/functional_block/power_supply/input_switch/sparkfun/spar_c6a3c4/README.md) | S1 SWITCH-SPDTSMD (unmatched) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6a3c4&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_c6a3c4](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_c6a3c4/README.md) | [R5 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

S1 switches BAT1 positive to VCC. Four sew-tab pairs carry LED drive and ground. LED2+ reaches 5_LED+ and LED3+ reaches 3_LED+ despite the different numbering.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 51 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

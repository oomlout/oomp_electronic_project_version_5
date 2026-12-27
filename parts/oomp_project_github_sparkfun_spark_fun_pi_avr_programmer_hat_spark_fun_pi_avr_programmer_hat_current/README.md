# HARDWARE/HAT/SparkFun_Pi_AVR_Programmer_HAT

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **37 of 50 eligible references (74.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 59 other references. The PCB contains 85 footprints. The last render placed 27 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C7 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1, D4, D5, D6, D7, D9 | 6 | [`electronic_led_1206_green`](https://oom.lt/electronic_led_1206_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| D2, D3, D8, D10 | 4 | [`electronic_led_1206_red`](https://oom.lt/electronic_led_1206_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placement_review |
| R1, R2, R3, R4, R5, R6, R7, R8, R9, R19, R20 | 11 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11, R12, R13, R14, R15, R16, R17, R18, R21, R22 | 11 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 10uF | EIA3216 | The exact normalized component is not present in the OOMP parts directory. |
| J1 | RASPBERRYPI-B+-GPIO | 2X20-SHROUDED | No supported OOMP component family could be inferred. |
| J2 | SPI | 1X06-SMD_RA_MALE | PCB pad count or mounting type conflicts with the inferred part. |
| JP5 | JUMPER-SMT_2_NC_PASTE_SILK | SMT-JUMPER_2_NC_PASTE_SILK | No supported OOMP component family could be inferred. |
| Q1 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q2 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q3 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q4 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| Q5 | 220mA/50V/3.5Ω | SOT23-3 | Component family was inferred, but package size was not. |
| S1 | SWITCH-MOMENTARY-2SMD | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | AT42QT1010 - UDFN | UDFN_USON_8_PAD | No supported OOMP component family could be inferred. |
| U2 | 74LVC4066 | SO14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_Pi_AVR_Programmer_HAT)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_pi_avr_programmer_hat_spark_fun_pi_avr_programmer_hat_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programmer](../../navigation/board_pattern/programmer/README.md) / [isp](../../navigation/board_pattern/programmer/isp/README.md) / [sparkfun](../../navigation/board_pattern/programmer/isp/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun Pi AVR Programmer HAT modules">](oomp_normalized/presentation/module_square.svg)

[Level translation](#level-translation-blocks) | [Indicator](#indicator-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Power supply](#power-supply-blocks)

### Level translation blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Signal translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/bus_channel/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/level_translation/bus_channel/sparkfun/spar_9abf7d/README.md) | Q1 220mA/50V/3.5Ω (unmatched) · [R13 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R14 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B2 · Signal translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/bus_channel/sparkfun/README.md) / [spar_9abf7d_b2](../../navigation/functional_block/level_translation/bus_channel/sparkfun/spar_9abf7d_b2/README.md) | Q2 220mA/50V/3.5Ω (unmatched) · [R10 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R12 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B3 · Signal translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/bus_channel/sparkfun/README.md) / [spar_9abf7d_b3](../../navigation/functional_block/level_translation/bus_channel/sparkfun/spar_9abf7d_b3/README.md) | Q3 220mA/50V/3.5Ω (unmatched) · [R15 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R16 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B4 · Signal translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/bus_channel/sparkfun/README.md) / [spar_9abf7d_b4](../../navigation/functional_block/level_translation/bus_channel/sparkfun/spar_9abf7d_b4/README.md) | Q4 220mA/50V/3.5Ω (unmatched) · [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R18 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B5 · Signal translation](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [bus_channel](../../navigation/functional_block/level_translation/bus_channel/README.md) / [sparkfun](../../navigation/functional_block/level_translation/bus_channel/sparkfun/README.md) / [spar_9abf7d_b5](../../navigation/functional_block/level_translation/bus_channel/sparkfun/spar_9abf7d_b5/README.md) | Q5 220mA/50V/3.5Ω (unmatched) · [R21 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R22 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B26 · 74lvc4066](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [74lvc4066](../../navigation/functional_block/level_translation/integrated/74lvc4066/README.md) / [sparkfun](../../navigation/functional_block/level_translation/integrated/74lvc4066/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/level_translation/integrated/74lvc4066/sparkfun/spar_9abf7d/README.md) | U2 74LVC4066 (unmatched) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [sparkfun](../../navigation/functional_block/indicator/status/power/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/indicator/status/power/sparkfun/spar_9abf7d/README.md) | [D1 GREEN](https://oom.lt/electronic_led_1206_green) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d/README.md) | [D4 GREEN](https://oom.lt/electronic_led_1206_green) · [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d_b8](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d_b8/README.md) | [D5 GREEN](https://oom.lt/electronic_led_1206_green) · [R5 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B9 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d_b9](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d_b9/README.md) | [D6 GREEN](https://oom.lt/electronic_led_1206_green) · [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B10 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d_b10](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d_b10/README.md) | [D7 GREEN](https://oom.lt/electronic_led_1206_green) · [R8 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B11 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d_b11](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d_b11/README.md) | [D9 GREEN](https://oom.lt/electronic_led_1206_green) · [R19 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B12 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d_b12](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d_b12/README.md) | [D10 RED](https://oom.lt/electronic_led_1206_red) · [R20 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B13 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d_b13](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d_b13/README.md) | [D2 RED](https://oom.lt/electronic_led_1206_red) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B14 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d_b14](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d_b14/README.md) | [D3 RED](https://oom.lt/electronic_led_1206_red) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B15 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_9abf7d_b15](../../navigation/functional_block/indicator/activity/sparkfun/spar_9abf7d_b15/README.md) | [D8 RED](https://oom.lt/electronic_led_1206_red) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/analog/capacitor/sparkfun/spar_9abf7d/README.md) | [C2 10nF](https://oom.lt/electronic_capacitor_0603_10_nano_farad) |
| [B17 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_9abf7d/README.md) | [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B18 · Resistor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [sparkfun](../../navigation/functional_block/analog/resistor/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/analog/resistor/sparkfun/spar_9abf7d/README.md) | [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/configuration/strap/sparkfun/spar_9abf7d/README.md) | JP5 JUMPER-SMT_2_NC_PASTE_SILK (unmatched) |
| [B20 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_9abf7d_b20](../../navigation/functional_block/configuration/strap/sparkfun/spar_9abf7d_b20/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B21 · Strap](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [sparkfun](../../navigation/functional_block/configuration/strap/sparkfun/README.md) / [spar_9abf7d_b21](../../navigation/functional_block/configuration/strap/sparkfun/spar_9abf7d_b21/README.md) | JP3 JUMPER-SMT_2_NO_SILK (unmatched) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B22 · AVR target](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/connector/header/sparkfun/spar_9abf7d/README.md) | J2 SPI (unmatched) |
| [B23 · Raspberry pi](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [host](../../navigation/functional_block/connector/host/README.md) / [raspberry_pi](../../navigation/functional_block/connector/host/raspberry_pi/README.md) / [sparkfun](../../navigation/functional_block/connector/host/raspberry_pi/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/connector/host/raspberry_pi/sparkfun/spar_9abf7d/README.md) | J1 RASPBERRYPI-B+-GPIO (unmatched) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/input/switch/sparkfun/spar_9abf7d/README.md) | S1 SWITCH-MOMENTARY-2SMD (unmatched) |
| [B25 · Touch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [touch](../../navigation/functional_block/input/touch/README.md) / [sparkfun](../../navigation/functional_block/input/touch/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/input/touch/sparkfun/spar_9abf7d/README.md) | U1 AT42QT1010 - UDFN (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_7b50df](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_7b50df/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B28 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B29 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_9abf7d/README.md) | [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B30 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_9abf7d](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_9abf7d/README.md) | [C7 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B31 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_9abf7d_b31](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_9abf7d_b31/README.md) | [C5 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
| [B32 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9abf7d&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_9abf7d_b32](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_9abf7d_b32/README.md) | [C6 10uF](https://oom.lt/electronic_capacitor_3216_avx_a_tantalum_10_micro_farad_16_volt) (candidate) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

JP1, JP3 and JP5 select target bias. Check voltage and enable before connecting the target. U2 gates translated signals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

32 blocks · 167 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J2](oomp_normalized/presentation/functional_blocks.html#B22) | AVR target | BRD_MOSI, BRD_MISO, BRD_SCK and BRD_RST reach U2. Check VCC_T. |
| [J1](oomp_normalized/presentation/functional_blocks.html#B23) | Pi programmer control | SCK, MOSI, MISO, RST and PGM_CTRL serve programming. RXI and TXO have no other endpoint. |
<!-- catalogue-blocks:end -->

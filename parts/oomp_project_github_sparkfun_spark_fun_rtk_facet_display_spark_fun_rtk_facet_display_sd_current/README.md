# Hardware/Display/SparkFun RTK Facet - Display SD

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_display_spark_fun_rtk_facet_display_sd_current/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **17 of 23 eligible references (73.9%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 48 footprints. The last render placed 16 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C6, C7 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_1206_4_7_micro_farad`](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C8 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C16, C28 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_1206_bottom_green`](https://oom.lt/electronic_led_1206_bottom_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R4 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | FPC_12_0.5MM_BACKFLIP | FPC_12_DOUBLESIDED_BACKFLIP | No supported OOMP component family could be inferred. |
| J2 | MICRO-SD-PUSH-PUSH-EXT-PIN | MICROSD-EXTERNALPIN | No supported OOMP component family could be inferred. |
| JP1 | CONN_061MM-LIF | FPC_6_1MM-LIF | Component family was inferred, but package size was not. |
| OLED1 | OLED0.66-TRIMTRIM | OLED-0.66-64X48-TRIM | Component family was inferred, but package size was not. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U13 | LIS2DH12NS | LGA-12-LISDH12-NOSILK | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_RTK_Facet)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_display_spark_fun_rtk_facet_display_sd_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [i2c](../../navigation/board_pattern/display_breakout/i2c/README.md) / [sparkfun](../../navigation/board_pattern/display_breakout/i2c/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun RTK Facet Display SD modules">](oomp_normalized/presentation/module_square.svg)

[Display](#display-blocks) | [Indicator](#indicator-blocks) | [Sensor](#sensor-blocks) | [Analog](#analog-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks) | [Input](#input-blocks) | [Memory](#memory-blocks) | [Power supply](#power-supply-blocks) | [Programming](#programming-blocks)

### Display blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · OLED and bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [sparkfun](../../navigation/functional_block/display/panel/oled/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/display/panel/oled/sparkfun/spar_53c1be/README.md) | OLED1 OLED0.66-TRIMTRIM (unmatched) · [R1 390k](https://oom.lt/electronic_resistor_0603_390000_ohm) · [C1 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 4.7uF](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) |

### Indicator blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [sparkfun](../../navigation/functional_block/indicator/activity/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/indicator/activity/sparkfun/spar_53c1be/README.md) | [D1 Green](https://oom.lt/electronic_led_1206_bottom_green) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · LIS2DH12NS](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis2dh12ns](../../navigation/functional_block/sensor/motion/lis2dh12ns/README.md) / [sparkfun](../../navigation/functional_block/sensor/motion/lis2dh12ns/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/sensor/motion/lis2dh12ns/sparkfun/spar_53c1be/README.md) | U13 LIS2DH12NS (unmatched) · [C28 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

### Analog blocks

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [sparkfun](../../navigation/functional_block/analog/capacitor/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/analog/capacitor/sparkfun/spar_53c1be/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B5 · Rail bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [sparkfun](../../navigation/functional_block/analog/rail_bias/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/analog/rail_bias/sparkfun/spar_53c1be/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [sparkfun](../../navigation/functional_block/configuration/address/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/configuration/address/sparkfun/spar_53c1be/README.md) | JP3 JUMPER-SMT_2_NO_SILK (unmatched) |
| [B7 · Pullup](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [sparkfun](../../navigation/functional_block/configuration/pullup/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/configuration/pullup/sparkfun/spar_53c1be/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Flex](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [sparkfun](../../navigation/functional_block/connector/flex/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/connector/flex/sparkfun/spar_53c1be/README.md) | J1 FPC_12_0.5MM_BACKFLIP (unmatched) |
| [B9 · Fpc](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [sparkfun](../../navigation/functional_block/connector/fpc/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/connector/fpc/sparkfun/spar_53c1be/README.md) | JP1 CONN_061MM-LIF (unmatched) |
| [B10 · OLED and sensor I²C](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/connector/header/sparkfun/spar_53c1be/README.md) | [J3 I2C_STANDARD_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

### Input blocks

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Switch](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [sparkfun](../../navigation/functional_block/input/switch/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/input/switch/sparkfun/spar_53c1be/README.md) | S1 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |

### Memory blocks

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Removable](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [sparkfun](../../navigation/functional_block/memory/removable/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/memory/removable/sparkfun/spar_53c1be/README.md) | J2 MICRO-SD-PUSH-PUSH-EXT-PIN (unmatched) |

### Power supply blocks

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_408fd1](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_408fd1/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_80ec79/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B15 · Bypass](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [sparkfun](../../navigation/functional_block/power_supply/bypass/sparkfun/README.md) / [spar_80ec79](../../navigation/functional_block/power_supply/bypass/sparkfun/spar_80ec79/README.md) | [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

### Programming blocks

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Reset bias](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [sparkfun](../../navigation/functional_block/programming/reset_bias/sparkfun/README.md) / [spar_53c1be](../../navigation/functional_block/programming/reset_bias/sparkfun/spar_53c1be/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

OLED1 and U13 share I²C via J1 and J3. SD_CIPO, SD_COPI, SD_SCK and SD_CS run separately between J1 and J2. JP1 carries switch and charge indication.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

16 blocks · 111 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B10) | OLED and sensor I²C | ESP_21/SDA and ESP_22/SCL reach J1, OLED1 and U13. SD signals use J1 separately. |
<!-- catalogue-blocks:end -->

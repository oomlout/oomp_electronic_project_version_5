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

OOMP matched **17 of 23 eligible references (73.9%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 60 other references. The PCB contains 48 footprints. The last render placed 16 component models. Check model coverage for OLED1, S1, U13, J2, JP1, J1, D1.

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

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display_breakout](../../navigation/board_pattern/display_breakout/README.md) / [i2c](../../navigation/board_pattern/display_breakout/i2c/README.md) / [example_0003](../board_pattern_display_breakout_i2c/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun RTK Facet Display SD modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0349/README.md) · [SPI](../interface_digital_spi/example/example_0157/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0264/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0299/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0308/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0118/README.md) |

[Panel](#circuit-1) | [Activity](#circuit-2) | [Motion sensor](#circuit-3) | [Capacitor](#circuit-4) | [Rail bias](#circuit-5) | [Address](#circuit-6) | [Pullup](#circuit-7) | [Flex](#circuit-8) | [Fpc](#circuit-9) | [I²C header](#circuit-10) | [Switch](#circuit-11) | [Removable](#circuit-12) | [3.3V rail bypass](#circuit-13) | [Reset bias](#circuit-14)

<a name="circuit-1"></a>
### Panel · OLED1 · OLED0.66-TRIMTRIM

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · OLED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0023](../functional_block_display_panel_oled/example/example_0023/README.md) | OLED1 OLED0.66-TRIMTRIM (unmatched) · [R1 390k](https://oom.lt/electronic_resistor_0603_390000_ohm) · [C1 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C5 4.7uF](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) |

<a name="circuit-2"></a>
### Activity · D1 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0550](../functional_block_indicator_activity/example/example_0550/README.md) | [D1 Green](https://oom.lt/electronic_led_1206_bottom_green) · [R5 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Motion sensor · U13 · LIS2DH12NS

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Motion sensor · U13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [motion](../../navigation/functional_block/sensor/motion/README.md) / [lis2dh12ns](../../navigation/functional_block/sensor/motion/lis2dh12ns/README.md) / [example_0001](../functional_block_sensor_motion_lis2dh12ns/example/example_0001/README.md)<br>↳ Local bypass · C28 0.1uF · 3.3V to GND<br>↳ Local bypass · C8 10uF · 3.3V to GND | U13 LIS2DH12NS (unmatched) · [C28 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C8 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |

<a name="circuit-4"></a>
### Capacitor · C7 · 1.0uF

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1058](../functional_block_analog_capacitor/example/example_1058/README.md) | [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Rail bias · R3 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1264](../functional_block_analog_rail_bias/example/example_1264/README.md) | [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-6"></a>
### Address · JP3 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Address · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [address](../../navigation/functional_block/configuration/address/README.md) / [example_0183](../functional_block_configuration_address/example/example_0183/README.md) | JP3 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-7"></a>
### Pullup · R4 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Pullup · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [pullup](../../navigation/functional_block/configuration/pullup/README.md) / [example_0032](../functional_block_configuration_pullup/example/example_0032/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-8"></a>
### Flex · J1 · FPC_12_0.5MM_BACKFLIP

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Flex · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0018](../functional_block_connector_flex/example/example_0018/README.md) | J1 FPC_12_0.5MM_BACKFLIP (unmatched) |

<a name="circuit-9"></a>
### Fpc · JP1 · CONN_061MM-LIF

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Fpc · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [fpc](../../navigation/functional_block/connector/fpc/README.md) / [example_0020](../functional_block_connector_fpc/example/example_0020/README.md) | JP1 CONN_061MM-LIF (unmatched) |

<a name="circuit-10"></a>
### I²C header · J3 · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · I²C header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1849](../functional_block_connector_header/example/example_1849/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J3 I2C_STANDARD_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-11"></a>
### Switch · S1 · MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0521](../functional_block_input_switch/example/example_0521/README.md) | S1 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |

<a name="circuit-12"></a>
### Removable · J2 · MICRO-SD-PUSH-PUSH-EXT-PIN

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Removable · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0074](../functional_block_memory_removable/example/example_0074/README.md) | J2 MICRO-SD-PUSH-PUSH-EXT-PIN (unmatched) |

<a name="circuit-13"></a>
### 3.3V rail bypass · 2 × 1.0uF · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · 3.3V rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B14 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B15 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1190](../functional_block_power_supply_bypass/example/example_1190/README.md) | [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-14"></a>
### Reset bias · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Reset bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=53c1be&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0110](../functional_block_programming_reset_bias/example/example_0110/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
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

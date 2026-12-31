# Hardware/Display/KiCad/SparkFun RTK Facet - Display SD

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_display_sd_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 20 eligible references (80.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 46 other references. The PCB contains 39 footprints. The last render placed 14 component models. Check model coverage for U1, J4, J1, J2, SW1, D1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4, C6, C7 | 3 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C16 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_1206_bottom_green`](https://oom.lt/electronic_led_1206_bottom_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J2 | 1 | [`electronic_connector_micro_sd_push_push_micro_sd_external_pin`](https://oom.lt/electronic_connector_micro_sd_push_push_micro_sd_external_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1 | 1 | [`electronic_resistor_0603_390000_ohm`](https://oom.lt/electronic_resistor_0603_390000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R2, R3, R4 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R5 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x12_FPC_0.5mm | SparkFun-Connector:FPC_0.5mm-12 | Component family was inferred, but package size was not. |
| J4 | Conn_01x06_FPC_1.0mm | SparkFun-Connector:FPC_1.0mm-6_LIF | Component family was inferred, but package size was not. |
| SW1 | SMD_5.2x5.2mm_h2.5mm | SparkFun-Switch:Push_SMD_5.2x5.2mm_h2.5mm | No supported OOMP component family could be inferred. |
| U1 | OLED_0.66" | SparkFun-Display:OLED_0.66-SMD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_RTK_Facet)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_rtk_facet_spark_fun_rtk_facet_display_sd_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [display](../../navigation/board_pattern/display/README.md) / [example_0008](../board_pattern_display/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun RTK Facet Display SD modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0247/README.md) · [SPI](../interface_digital_spi/example/example_0100/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0181/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0212/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0213/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0080/README.md) |

**Still to verify** · Original PCB has zones but no routed segments or vias. U1.11–13 are unassigned despite separate RESET and D/C networks. Recover routed CAD and verify the intended panel connections.

[Panel](#circuit-1) | [Reset bias](#circuit-2) | [Mode](#circuit-3) | [Removable](#circuit-4) | [Activity](#circuit-5) | [Flex](#circuit-6) | [I²C header](#circuit-7) | [Switch](#circuit-8) | [3.3V rail bypass](#circuit-9)

<a name="circuit-1"></a>
### Panel · U1 · OLED_0.66"

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Panel · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [display](../../navigation/functional_block/display/README.md) / [panel](../../navigation/functional_block/display/panel/README.md) / [oled](../../navigation/functional_block/display/panel/oled/README.md) / [example_0022](../functional_block_display_panel_oled/example/example_0022/README.md)<br>↳ Local bypass · C1 2.2uF · Net-(U1-VCC) to GND | U1 OLED_0.66" (unmatched) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C3 1.0uF](https://oom.lt/electronic_capacitor_0805_1_micro_farad) · [C1 2.2uF](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad) · [C5 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [R1 390k](https://oom.lt/electronic_resistor_0603_390000_ohm) |

<a name="circuit-2"></a>
### Reset bias · R2 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Reset bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0100](../functional_block_programming_reset_bias/example/example_0100/README.md) | [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [C7 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-3"></a>
### Mode · JP3 · ~

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Mode · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0049](../functional_block_configuration_mode/example/example_0049/README.md) | JP3 ~ (unmatched) · [R3 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-4"></a>
### Removable · J2 · microSD

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Removable · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0068](../functional_block_memory_removable/example/example_0068/README.md) | [J2 microSD](https://oom.lt/electronic_connector_micro_sd_push_push_micro_sd_external_pin) · [R4 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-5"></a>
### Activity · D1 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0474](../functional_block_indicator_activity/example/example_0474/README.md) | [D1 Green](https://oom.lt/electronic_led_1206_bottom_green) · [R5 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-6"></a>
### Flex · Conn_01x06_FPC_1.0mm · Conn_01x12_FPC_0.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Flex · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0016](../functional_block_connector_flex/example/example_0016/README.md) | J4 Conn_01x06_FPC_1.0mm (unmatched) |
| [B7 · Flex · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [flex](../../navigation/functional_block/connector/flex/README.md) / [example_0017](../functional_block_connector_flex/example/example_0017/README.md) | J1 Conn_01x12_FPC_0.5mm (unmatched) |

<a name="circuit-7"></a>
### I²C header · J3 · 4 pads · 2.54 mm

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · I²C header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1661](../functional_block_connector_header/example/example_1661/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | [J3 I2C](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-8"></a>
### Switch · SW1 · SMD_5.2x5.2mm_h2.5mm

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0507](../functional_block_input_switch/example/example_0507/README.md) | SW1 SMD_5.2x5.2mm_h2.5mm (unmatched) |

<a name="circuit-9"></a>
### 3.3V rail bypass · 2 × 1.0uF · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B10 · 3.3V rail bypass · C16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1032](../functional_block_power_supply_bypass/example/example_1032/README.md) | [C16 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B11 · 3.3V rail bypass · C4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1033](../functional_block_power_supply_bypass/example/example_1033/README.md) | [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B12 · 3.3V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3b031c&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1034](../functional_block_power_supply_bypass/example/example_1034/README.md) | [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

RESET and D/C networks have no panel peers despite their names. OLED D1 and D2 share SDA. J1 carries separate SD SPI. J4 shares VUSB, CHARGE_LED and POWER_BTN.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

12 blocks · 92 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original PCB has zones but no routed segments or vias. U1.11–13 are unassigned despite separate RESET and D/C networks. Recover routed CAD and verify the intended panel connections.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J3](oomp_normalized/presentation/functional_blocks.html#B8) | OLED bus | ESP_21/SDA feeds D1 and D2. ESP_22/SCL reaches D0. Pins 1–2 are GND and 3.3V. |
<!-- catalogue-blocks:end -->

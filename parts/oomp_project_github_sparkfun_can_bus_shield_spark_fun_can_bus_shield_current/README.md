# Hardware/SparkFun_CAN-Bus_Shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 31 eligible references (61.3%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 30 other references. The PCB contains 48 footprints. The last render placed 18 component models. Check model coverage for Q1, U4, U2, U6, D5, U5, U7, U3, F1, S2, D1, U1, X1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C8 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0603_560_pico_farad`](https://oom.lt/electronic_capacitor_0603_560_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C4 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C5, C7 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C9 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_diode_schottky_sma_onsemi_mbra140t3g`](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |
| D2, D3 | 2 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D4 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R12 | 2 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R13 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D5 | PESD1CAN | SOT23-3 | Component family was inferred, but package size was not. |
| F1 | PTCTHERMISTOR1206 | PTC-1206 | No supported OOMP component family could be inferred. |
| Q1 | 16MHz | CRYSTAL-SMD-5X3 | Component family was inferred, but package size was not. |
| S2 | RESET | TACTILE-SWITCH-SMD | No supported OOMP component family could be inferred. |
| U1 | USD-SOCKET | MICROSD_1_1 | No supported OOMP component family could be inferred. |
| U2 | ARDUINO_R3_SHIELD | UNO_R3_SHIELD | No supported OOMP component family could be inferred. |
| U3 | JST_VERTICAL | JST-6-SMD-VERT-1.0MM | No supported OOMP component family could be inferred. |
| U4 | MCP2515 | SO-18W | No supported OOMP component family could be inferred. |
| U5 | MCP2551 | SO08 | No supported OOMP component family could be inferred. |
| U6 | HEX_CONVERTER | SO016 | No supported OOMP component family could be inferred. |
| U7 | — | JOYSTICK_MINI | No supported OOMP component family could be inferred. |
| X1 | DB9 Plug | DB9_MALE | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/CAN-Bus_Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_can_bus_shield_spark_fun_can_bus_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [can](../../navigation/board_pattern/interface/can/README.md) / [example_0004](../board_pattern_interface_can/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun CAN Bus Shield modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [SPI](../interface_digital_spi/example/example_0444/README.md) · [UART](../interface_digital_uart/example/example_0523/README.md) · [CAN](../interface_industrial_can/example/example_0007/README.md) |
| [Form factor](../form_factor/README.md) | [Arduino Uno](../form_factor_arduino_uno/example/example_0034/README.md) |
| [Connector standard](../connector_standard/README.md) | [Arduino Uno headers](../connector_standard_expansion_arduino_uno/example/example_0034/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0816/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0912/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0907/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Crystal](#circuit-1) | [Can bus](#circuit-2) | [Removable](#circuit-3) | [Input](#circuit-4) | [Activity](#circuit-5) | [Indicator](#circuit-6) | [Can bus](#circuit-7) | [Strap](#circuit-8) | [Arduino shield](#circuit-9) | [D sub](#circuit-10) | [Power and data header](#circuit-11) | [CAN header](#circuit-12) | [Jst](#circuit-13) | [Joystick](#circuit-14) | [5V rail bypass](#circuit-15) | [Reset](#circuit-16) | [Test contacts](#circuit-17)

<a name="circuit-1"></a>
### Crystal · Q1 · 16MHz

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Crystal · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [clock](../../navigation/functional_block/clock/README.md) / [crystal](../../navigation/functional_block/clock/crystal/README.md) / [example_0198](../functional_block_clock_crystal/example/example_0198/README.md) | Q1 16MHz (unmatched) · [C5 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) · [C7 22pF](https://oom.lt/electronic_capacitor_0603_22_pico_farad) |

<a name="circuit-2"></a>
### Can bus · U5 · MCP2551

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Can bus · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can_bus](../../navigation/functional_block/communication/can_bus/README.md) / [mcp2551](../../navigation/functional_block/communication/can_bus/mcp2551/README.md) / [example_0001](../functional_block_communication_can_bus_mcp2551/example/example_0001/README.md) | U5 MCP2551 (unmatched) · [R13 4.7K](https://oom.lt/electronic_resistor_0603_4700_ohm) · D5 PESD1CAN (unmatched) · [R10 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [R12 100](https://oom.lt/electronic_resistor_0603_100_ohm) · [C2 560pF](https://oom.lt/electronic_capacitor_0603_560_pico_farad) · [C3 560pF](https://oom.lt/electronic_capacitor_0603_560_pico_farad) |

<a name="circuit-3"></a>
### Removable · U1 · USD-SOCKET

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Removable · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [removable](../../navigation/functional_block/memory/removable/README.md) / [example_0111](../functional_block_memory_removable/example/example_0111/README.md) | U1 USD-SOCKET (unmatched) · U6 HEX_CONVERTER (unmatched) · [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C9 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-4"></a>
### Input · F1 · PTCTHERMISTOR1206

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Input · F1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [input](../../navigation/functional_block/power_supply/input/README.md) / [example_0004](../functional_block_power_supply_input/example/example_0004/README.md) | F1 PTCTHERMISTOR1206 (unmatched) · [D1 MBRA140](https://oom.lt/electronic_diode_schottky_sma_onsemi_mbra140t3g) · [C4 4.7uF](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-5"></a>
### Activity · 2 × GREEN

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Activity · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0961](../functional_block_indicator_activity/example/example_0961/README.md) | [D2 GREEN](https://oom.lt/electronic_led_0603_green) · [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B6 · Activity · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0962](../functional_block_indicator_activity/example/example_0962/README.md) | [D3 GREEN](https://oom.lt/electronic_led_0603_green) · [R3 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Indicator · D4 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Indicator · D4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0367](../functional_block_indicator_status_power/example/example_0367/README.md) | [D4 RED](https://oom.lt/electronic_led_0603_red) · [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-7"></a>
### Can bus · U4 · MCP2515

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Can bus · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can_bus](../../navigation/functional_block/communication/can_bus/README.md) / [mcp2515](../../navigation/functional_block/communication/can_bus/mcp2515/README.md) / [example_0002](../functional_block_communication_can_bus_mcp2515/example/example_0002/README.md)<br>↳ Local bypass · C1 0.1uF · 5V to GND (inferred, 2.84 mm) | U4 MCP2515 (unmatched) |
| [B21 · Local bypass for U4 (inferred) · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1081](../functional_block_power_supply_bypass/example/example_1081/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-8"></a>
### Strap · 5 × JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL · JUMPER-PAD-2-NC_BY_TRACE

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Strap · SJ3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1181](../functional_block_configuration_strap/example/example_1181/README.md) | SJ3 JUMPER-PAD-2-NC_BY_TRACE (unmatched) |
| [B10 · Strap · SJ1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1182](../functional_block_configuration_strap/example/example_1182/README.md) | SJ1 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B11 · Strap · SJ2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1183](../functional_block_configuration_strap/example/example_1183/README.md) | SJ2 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B12 · Strap · SJ4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1184](../functional_block_configuration_strap/example/example_1184/README.md) | SJ4 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B13 · Strap · SJ5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1185](../functional_block_configuration_strap/example/example_1185/README.md) | SJ5 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |
| [B14 · Strap · SJ6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_1186](../functional_block_configuration_strap/example/example_1186/README.md) | SJ6 JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL (unmatched) |

<a name="circuit-9"></a>
### Arduino shield · U2 · 32 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Arduino shield · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino](../../navigation/functional_block/connector/arduino/README.md) / [example_0061](../functional_block_connector_arduino/example/example_0061/README.md)<br>U2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U2 ARDUINO_R3_SHIELD (unmatched) |

<a name="circuit-10"></a>
### D sub · X1 · DB9 Plug

| Circuit and taxonomy | Components |
|---|---|
| [B16 · D sub · X1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [d_sub](../../navigation/functional_block/connector/d_sub/README.md) / [example_0005](../functional_block_connector_d_sub/example/example_0005/README.md) | X1 DB9 Plug (unmatched) |

<a name="circuit-11"></a>
### Power and data header · JP1 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3022](../functional_block_connector_header/example/example_3022/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 DNP (unmatched) |

<a name="circuit-12"></a>
### CAN header · JP5 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B18 · CAN header · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_3023](../functional_block_connector_header/example/example_3023/README.md)<br>JP5 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [can](../../navigation/functional_block/connector/can/README.md) / [header](../../navigation/functional_block/connector/can/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/can/header/2_54_mm/README.md) | JP5 DNP (unmatched) |

<a name="circuit-13"></a>
### Jst · U3 · 6 pads · 1 mm

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Jst · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [jst](../../navigation/functional_block/connector/jst/README.md) / [example_0140](../functional_block_connector_jst/example/example_0140/README.md)<br>U3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [jst](../../navigation/functional_block/connector/unclassified/jst/README.md) / [1_mm](../../navigation/functional_block/connector/unclassified/jst/1_mm/README.md) | U3 JST_VERTICAL (unmatched) |

<a name="circuit-14"></a>
### Joystick · U7 · JOYSTICK_MINI

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Joystick · U7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [joystick](../../navigation/functional_block/input/joystick/README.md) / [example_0018](../functional_block_input_joystick/example/example_0018/README.md) | U7 JOYSTICK_MINI (unmatched) |

<a name="circuit-15"></a>
### 5V rail bypass · C6 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · 5V rail bypass · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1081](../functional_block_power_supply_bypass/example/example_1081/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-16"></a>
### Reset · S2 · RESET

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0224](../functional_block_programming_reset/example/example_0224/README.md) | S2 RESET (unmatched) |

<a name="circuit-17"></a>
### Test contacts · 2 × TEST-POINT3X5

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1214](../functional_block_test_contact/example/example_1214/README.md) | TP1 TEST-POINT3X5 (unmatched) |
| [B25 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fbb75d&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1215](../functional_block_test_contact/example/example_1215/README.md) | TP2 TEST-POINT3X5 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U4 uses explicit MCP2515 value on MCP2510 symbol. U5 drives CANH/L. SJ4-6 select DB9 contacts. GPS uses SJ1/2. The microSD shares SPI and returns MISO directly.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

25 blocks · 177 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [U2](oomp_normalized/presentation/functional_blocks.html#B15) | Arduino R3 host | SPI selects U4 or the card. UART or D4/5 can route to the GPS socket via SJ1/2. Also reaches joystick, LEDs, LCD, A0, reset and rails. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B17) | LCD option | DNP polarized row for U2 D6 labelled LCD with 5V and ground. Protocol unspecified. |
| [JP5](oomp_normalized/presentation/functional_blocks.html#B18) | CAN access | DNP breakout of U5 CANH and CANL with 5V and ground. |
<!-- catalogue-blocks:end -->

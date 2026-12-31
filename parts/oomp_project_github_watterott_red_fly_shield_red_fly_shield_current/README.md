# RedFly-Shield_v11

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **17 of 28 eligible references (60.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C3, C5, C6, C7 | 5 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R0, R1, R2, R4, R5 | 5 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6, R7, R10 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| WLAN0 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A6 | UNO | DUEMILANOVE | No supported OOMP component family could be inferred. |
| C1 | 10uF | 153CLV-0505 | Component family was inferred, but package size was not. |
| C4 | 10uF | 153CLV-0505 | Component family was inferred, but package size was not. |
| C8 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| C9 | 2uF | C0603 | The exact normalized component is not present in the OOMP parts directory. |
| GND0 | SMD2 | SMD1,27-2,54 | No supported OOMP component family could be inferred. |
| IC1 | 74LVC244 | SO20W | No supported OOMP component family could be inferred. |
| RESET0 | SMD2 | SMD1,27-2,54 | Component family was inferred, but package size was not. |
| U1 | TS1117-3.3V | SOT223 | No supported OOMP component family could be inferred. |
| UART_WIFI0 | FTDI-3V3 | FTDI | No supported OOMP component family could be inferred. |
| WIFI0 | RS9110-N-11-22 | RS9110-N-11-21 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/RedFly-Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [wifi](../../navigation/board_pattern/radio/wifi/README.md) / [example_0011](../board_pattern_radio_wifi/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="RedFly-Shield_v11 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0546/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0949/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0843/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0378/README.md) |

[UNO host](#circuit-1) | [Host buffer and straps](#circuit-2) | [RS9110 module](#circuit-3) | [TS1117 supply](#circuit-4) | [FTDI access](#circuit-5) | [WLAN LED](#circuit-6)

<a name="circuit-1"></a>
### UNO host · A6 · 28 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · UNO host · A6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [example_0023](../functional_block_connector_arduino_shield/example/example_0023/README.md)<br>A6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [header](../../navigation/functional_block/connector/arduino_shield/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/README.md) / [multi_bank](../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | A6 UNO (unmatched) · RESET0 SMD2 (unmatched) · GND0 SMD2 (unmatched) |

<a name="circuit-2"></a>
### Host buffer and straps · IC1 · 74LVC244

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Host buffer and straps · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [buffer](../../navigation/functional_block/interface/buffer/README.md) / [example_0002](../functional_block_interface_buffer/example/example_0002/README.md)<br>↳ Local bypass · C5 100nF · +3V3 to GND | IC1 74LVC244 (unmatched) · [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R5 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R8 220](https://oom.lt/electronic_resistor_0603_220_ohm) · [R9 220](https://oom.lt/electronic_resistor_0603_220_ohm) · TX0 SJ2W (unmatched) · RX0 SJ2W (unmatched) · RST0 SJ (unmatched) · [C5 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### RS9110 module · WIFI0 · RS9110-N-11-22

| Circuit and taxonomy | Components |
|---|---|
| [B3 · RS9110 module · WIFI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [radio](../../navigation/functional_block/radio/README.md) / [wifi](../../navigation/functional_block/radio/wifi/README.md) / [example_0005](../functional_block_radio_wifi/example/example_0005/README.md) | WIFI0 RS9110-N-11-22 (unmatched) · [R0 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R10 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [C6 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C7 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C8 2uF (unmatched) · C9 2uF (unmatched) |

<a name="circuit-4"></a>
### TS1117 supply · U1 · TS1117-3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · TS1117 supply · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [3_3_volt](../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/README.md) / [example_0004](../functional_block_power_supply_linear_regulator_3_3_volt/example/example_0004/README.md) | U1 TS1117-3.3V (unmatched) · C1 10uF (unmatched) · [C2 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C3 100nF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · C4 10uF (unmatched) · UNK3V3 SJ2W (unmatched) |

<a name="circuit-5"></a>
### FTDI access · UART_WIFI0 · 6 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · FTDI access · UART_WIFI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [data](../../navigation/functional_block/connector/header/data/README.md) / [example_0019](../functional_block_connector_header_data/example/example_0019/README.md)<br>UART_WIFI0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | UART_WIFI0 FTDI-3V3 (unmatched) · [R6 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### WLAN LED · WLAN0 · LEDCHIPLED_0805

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · WLAN LED · WLAN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db3c16&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0448](../functional_block_indicator_status/example/example_0448/README.md) | [WLAN0 LEDCHIPLED_0805](https://oom.lt/electronic_led_0805) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

### Circuit diagrams

[UNO host](oomp_normalized/presentation/modules/B1.svg) · [Host buffer and straps](oomp_normalized/presentation/modules/B2.svg) · [RS9110 module](oomp_normalized/presentation/modules/B3.svg) · [TS1117 supply](oomp_normalized/presentation/modules/B4.svg) · [FTDI access](oomp_normalized/presentation/modules/B5.svg) · [WLAN LED](oomp_normalized/presentation/modules/B6.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 8780bdff55](https://github.com/watterott/RedFly-Shield/tree/8780bdff55749634d0986f1b4b9a291d4b94ac51) · [Source manifest](../../config/part_details/oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 17 placements, 0 missing models and 0 placements to review. 11 footprints remain unmatched.

Original design from [watterott/RedFly-Shield](https://github.com/watterott/RedFly-Shield). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_red_fly_shield_red_fly_shield_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A Redpine RS9110 module connects to selectable UNO serial pins through a 74LVC244. A separate FTDI port reaches the radio directly through series resistors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 148 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the 3V3 source, UART straps and reset link before using an external adapter.
<!-- catalogue-blocks:end -->

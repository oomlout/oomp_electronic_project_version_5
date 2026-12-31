# CP2102N-Breakout_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 28 eligible references (67.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C6 | 3 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1 | 1 | [`electronic_fuse_0805_resettable`](https://oom.lt/electronic_fuse_0805_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R7, R9 | 5 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0402_2200_ohm`](https://oom.lt/electronic_resistor_0402_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RU0 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RX0, TX0 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CLK0 | PAD-0.5_NC | PAD-0.5_NC | Component family was inferred, but package size was not. |
| D1 | D_ESD5V3U2U-03F | SOT723 | Component family was inferred, but package size was not. |
| FTDI0 | FTDI | FTDI | No supported OOMP component family could be inferred. |
| IC1 | CP2102N-QFN24 | QFN24-PAD | No supported OOMP component family could be inferred. |
| IO2 | PAD-0.5_NC | PAD-0.5_NC | No supported OOMP component family could be inferred. |
| RTS0 | PAD-0.5_NC | PAD-0.5_NC | Component family was inferred, but package size was not. |
| SW0 | SW-2UM-CUS22B | CUS22B | No supported OOMP component family could be inferred. |
| T1 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| USB0 | USB-MICROB-2 | USB-MICROB-10118194 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/CP2102N-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_uart](../../navigation/board_pattern/interface/usb_uart/README.md) / [example_0025](../board_pattern_interface_usb_uart/example/example_0025/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="CP2102N-Breakout_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0547/README.md) · [USB data](../interface_digital_usb/example/example_0375/README.md) |
| [Component role](../component_role/README.md) | [USB data-line protection device](../component_role_connector_usb_data_line_protection/example/example_0022/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0288/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0950/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0379/README.md) |

[USB input](#circuit-1) | [CP2102N bridge](#circuit-2) | [DTR and TX translation](#circuit-3) | [Serial header](#circuit-4) | [RX and TX activity](#circuit-5) | [Bridge pads](#circuit-6)

<a name="circuit-1"></a>
### USB input · USB0 · USB-MICROB-2

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB input · USB0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [micro_b](../../navigation/functional_block/connector/usb/micro_b/README.md) / [example_0004](../functional_block_connector_usb_micro_b/example/example_0004/README.md) | USB0 USB-MICROB-2 (unmatched) · [RU0 0](https://oom.lt/electronic_resistor_0402_0_ohm) · [F1 0.5A](https://oom.lt/electronic_fuse_0805_resettable) · D1 D_ESD5V3U2U-03F (unmatched) · [C1 10n](https://oom.lt/electronic_capacitor_0402_10_nano_farad) |

<a name="circuit-2"></a>
### CP2102N bridge · IC1 · CP2102N-QFN24

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · CP2102N bridge · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [example_0012](../functional_block_communication_usb_uart/example/example_0012/README.md)<br>↳ Local bypass · C4 100n · +3V3 to GND<br>↳ Local bypass · C5 4u7 · +3V3 to GND | IC1 CP2102N-QFN24 (unmatched) · [R1 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 4u7](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 4u7](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) |

<a name="circuit-3"></a>
### DTR and TX translation · T1 · BSS138PS

The MOSFET circuit connects signals that use different logic voltages.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · DTR and TX translation · T1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [mosfet](../../navigation/functional_block/level_translation/mosfet/README.md) / [example_0011](../functional_block_level_translation_mosfet/example/example_0011/README.md) | T1 BSS138PS (unmatched) · [R4 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) · [R5 2k2](https://oom.lt/electronic_resistor_0402_2200_ohm) |

<a name="circuit-4"></a>
### Serial header · FTDI0 · 6 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Serial header · FTDI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0053](../functional_block_connector_header_power_data/example/example_0053/README.md)<br>FTDI0 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | FTDI0 FTDI (unmatched) · SW0 SW-2UM-CUS22B (unmatched) · [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [R6 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [R7 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R8 100](https://oom.lt/electronic_resistor_0402_100_ohm) · [R9 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-5"></a>
### RX and TX activity · RX0 · red

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · RX and TX activity · RX0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0445](../functional_block_indicator_status/example/example_0445/README.md) | [RX0 red](https://oom.lt/electronic_led_0603_red) · [TX0 red](https://oom.lt/electronic_led_0603_red) · [R2 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R3 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

<a name="circuit-6"></a>
### Bridge pads · CLK0 · PAD-0.5_NC

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Bridge pads · CLK0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1283](../functional_block_test_contact/example/example_1283/README.md) | CLK0 PAD-0.5_NC (unmatched) · IO2 PAD-0.5_NC (unmatched) · RTS0 PAD-0.5_NC (unmatched) |

### Circuit diagrams

[USB input](oomp_normalized/presentation/modules/B1.svg) · [CP2102N bridge](oomp_normalized/presentation/modules/B2.svg) · [DTR and TX translation](oomp_normalized/presentation/modules/B3.svg) · [Serial header](oomp_normalized/presentation/modules/B4.svg) · [RX and TX activity](oomp_normalized/presentation/modules/B5.svg) · [Bridge pads](oomp_normalized/presentation/modules/B6.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[USB data-line protection device](oomp_normalized/presentation/classifications/component_role_connector_usb_data_line_protection.svg) · [USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg)

[Source at 5ee5a8a3bf](https://github.com/watterott/CP2102N-Breakout/tree/5ee5a8a3bf90f1b67c816f5c41f6d24b259d0ba0) · [Source manifest](../../config/part_details/oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 19 placements, 0 missing models and 0 placements to review. 9 footprints remain unmatched.

Original design from [watterott/CP2102N-Breakout](https://github.com/watterott/CP2102N-Breakout). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The CP2102N converts USB to a serial interface. A switch selects the FTDI header supply.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 97 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify switch position, logic levels and whether the exposed control pads are populated.
<!-- catalogue-blocks:end -->

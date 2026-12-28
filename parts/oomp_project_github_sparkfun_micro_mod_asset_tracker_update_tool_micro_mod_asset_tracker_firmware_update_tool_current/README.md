# Hardware/MicroMod_Asset_Tracker_Firmware_Update_Tool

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

OOMP matched **6 of 7 eligible references (85.7%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 40 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J5 | MICROMOD-2222 | M.2-CARD-E-22 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_Asset_Tracker_Update_Tool)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_asset_tracker_update_tool_micro_mod_asset_tracker_firmware_update_tool_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programmer](../../navigation/board_pattern/programmer/README.md) / [usb_uart](../../navigation/board_pattern/programmer/usb_uart/README.md) / [example_0001](../board_pattern_programmer_usb_uart/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Micro Mod Asset Tracker Firmware Update Tool modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0200/README.md) · [USB data](../interface_digital_usb/example/example_0136/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0302/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0338/README.md) |

[Indicator](#circuit-1) | [Usb uart](#circuit-2) | [Strap](#circuit-3) | [Return only header](#circuit-4) | [Power header](#circuit-5) | [Micromod](#circuit-6) | [3.3V rail bypass](#circuit-7)

<a name="circuit-1"></a>
### Indicator · D1 · BLUE

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0233](../functional_block_indicator_status_power/example/example_0233/README.md) | [D1 BLUE](https://oom.lt/electronic_led_0603_blue) · [R1 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-2"></a>
### Usb uart · U2 · CH340C

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Usb uart · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340](../../navigation/functional_block/communication/usb_uart/ch340/README.md) / [example_0020](../functional_block_communication_usb_uart_ch340/example/example_0020/README.md) | [U2 CH340C](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_sop_16_wch_ch340c) |

<a name="circuit-3"></a>
### Strap · 8 × JUMPER-COMBO_2_NC_TRACE

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Strap · CTS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0683](../functional_block_configuration_strap/example/example_0683/README.md) | CTS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B4 · Strap · DCD0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0685](../functional_block_configuration_strap/example/example_0685/README.md) | DCD0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B5 · Strap · DSR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0686](../functional_block_configuration_strap/example/example_0686/README.md) | DSR0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B6 · Strap · DTR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0687](../functional_block_configuration_strap/example/example_0687/README.md) | DTR0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B7 · Strap · RI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0688](../functional_block_configuration_strap/example/example_0688/README.md) | RI0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B8 · Strap · RTS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0689](../functional_block_configuration_strap/example/example_0689/README.md) | RTS0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B9 · Strap · RXI0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0690](../functional_block_configuration_strap/example/example_0690/README.md) | RXI0 JUMPER-COMBO_2_NC_TRACE (unmatched) |
| [B10 · Strap · TXO0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0684](../functional_block_configuration_strap/example/example_0684/README.md) | TXO0 JUMPER-COMBO_2_NC_TRACE (unmatched) |

<a name="circuit-4"></a>
### Return only header · J1 · 1 pads

| Circuit and taxonomy | Components |
|---|---|
| [B11 · Return only header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1966](../functional_block_connector_header/example/example_1966/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [ground](../../navigation/functional_block/connector/ground/README.md) / [header](../../navigation/functional_block/connector/ground/header/README.md) | [J1 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-5"></a>
### Power header · J2 · 1 pads

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Power header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1967](../functional_block_connector_header/example/example_1967/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) | [J2 CONN_01PTH_NO_SILK_YES_STOP](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) |

<a name="circuit-6"></a>
### Micromod · J5 · MICROMOD-2222

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Micromod · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [example_0006](../functional_block_connector_micromod/example/example_0006/README.md) | J5 MICROMOD-2222 (unmatched) |

<a name="circuit-7"></a>
### 3.3V rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B14 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5e11f3&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1321](../functional_block_power_supply_bypass/example/example_1321/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 TXO reaches SARA_TXD_I via TXO0. SARA_RXD_O reaches RXI via RXI0. Six modem controls have separate links.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

14 blocks · 124 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->

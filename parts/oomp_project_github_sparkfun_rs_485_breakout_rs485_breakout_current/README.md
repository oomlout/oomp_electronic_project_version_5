# Hardware/RS485_Breakout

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

OOMP matched **11 of 14 eligible references (78.6%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP6, JP7, JP8, JP15 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP9 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| LED3 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | M03SCREW | SCREWTERMINAL-3.5MM-3 | No supported OOMP component family could be inferred. |
| JP4 | RJ45-8PTH | RJ45-8 | No supported OOMP component family could be inferred. |
| U2 | RS485SOIC | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/RS-485_Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_rs_485_breakout_rs485_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [rs485](../../navigation/board_pattern/interface/rs485/README.md) / [example_0001](../board_pattern_interface_rs485/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="RS485 Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0182/README.md) · [RS-485](../interface_industrial_rs485/example/example_0001/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0266/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0301/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0309/README.md) |

**Still to verify** · Resolve R4 termination value 220 against the 22OHM symbol.

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Activity](#circuit-1) | [Rs485](#circuit-2) | [Rs485](#circuit-3) | [RS-485 header](#circuit-4) | [Data only header](#circuit-5) | [UART header](#circuit-6) | [Modular](#circuit-7) | [Terminal](#circuit-8)

<a name="circuit-1"></a>
### Activity · LED3 · Green

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Activity · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [activity](../../navigation/functional_block/indicator/activity/README.md) / [example_0551](../functional_block_indicator_activity/example/example_0551/README.md) | [LED3 Green](https://oom.lt/electronic_led_0603_green) · [R3 330](https://oom.lt/electronic_resistor_0603_330_ohm) |

<a name="circuit-2"></a>
### Rs485 · R4 · 220

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rs485 · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs485](../../navigation/functional_block/communication/rs485/README.md) / [termination](../../navigation/functional_block/communication/rs485/termination/README.md) / [example_0001](../functional_block_communication_rs485_termination/example/example_0001/README.md) | [R4 220](https://oom.lt/electronic_resistor_0603_220_ohm) |

<a name="circuit-3"></a>
### Rs485 · U2 · RS485SOIC

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rs485 · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs485](../../navigation/functional_block/communication/rs485/README.md) / [transceiver](../../navigation/functional_block/communication/rs485/transceiver/README.md) / [example_0001](../functional_block_communication_rs485_transceiver/example/example_0001/README.md)<br>↳ Local bypass · C3 0.1uF · VCC to GND (inferred, 2.14 mm) | U2 RS485SOIC (unmatched) |
| [B9 · Local bypass for U2 (inferred) · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1089](../functional_block_power_supply_bypass/example/example_1089/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-4"></a>
### RS-485 header · JP3 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · RS-485 header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1850](../functional_block_connector_header/example/example_1850/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [rs485](../../navigation/functional_block/connector/rs485/README.md) / [header](../../navigation/functional_block/connector/rs485/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/rs485/header/2_54_mm/README.md) | [JP3 M03PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-5"></a>
### Data only header · JP1 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Data only header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1851](../functional_block_connector_header/example/example_1851/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP1 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-6"></a>
### UART header · JP9 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · UART header · JP9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1852](../functional_block_connector_header/example/example_1852/README.md)<br>JP9 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [uart](../../navigation/functional_block/connector/uart/README.md) / [header](../../navigation/functional_block/connector/uart/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | [JP9 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-7"></a>
### Modular · JP4 · RJ45-8PTH

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Modular · JP4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [modular](../../navigation/functional_block/connector/modular/README.md) / [example_0014](../functional_block_connector_modular/example/example_0014/README.md) | JP4 RJ45-8PTH (unmatched) |

<a name="circuit-8"></a>
### Terminal · JP2 · M03SCREW

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Terminal · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=542366&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0191](../functional_block_connector_terminal/example/example_0191/README.md) | JP2 M03SCREW (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 DI connects RX-I and RO connects TX-O. RTS controls both DE and /RE. R4 spans A and B.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

9 blocks · 39 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Resolve R4 termination value 220 against the 22OHM symbol.
<!-- catalogue-blocks:end -->

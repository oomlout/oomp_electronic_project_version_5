# CANdiy-FD-Shield_v11

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **10 of 51 eligible references (19.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 59 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3, PWR0 | 3 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_120_ohm`](https://oom.lt/electronic_resistor_0603_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6 | 3 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| A1 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| A2 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| A3 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| A4 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| A5 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| AREF0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| C2 | 2u | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| C4 | 2u | C0402 | The exact normalized component is not present in the OOMP parts directory. |
| CAN1 | RJ45-6L-B | RJ45-NO-SHIELD | Component family was inferred, but package size was not. |
| CAN2 | RJ45-6L-B | RJ45-NO-SHIELD | Component family was inferred, but package size was not. |
| D1 | D_SCHOTTKY-SOD323 | SOD323 | Component family was inferred, but package size was not. |
| GND0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| GND.0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| IC1 | MCP2517FDT-H/SL | SO14 | No supported OOMP component family could be inferred. |
| IC3 | MCP2562FDT-E/SN | SO08 | No supported OOMP component family could be inferred. |
| JP1 | JP1E | JP1 | No supported OOMP component family could be inferred. |
| JP2 | JP1E | JP1 | No supported OOMP component family could be inferred. |
| JP3 | JP1E | JP1 | No supported OOMP component family could be inferred. |
| Q1 | 20MHz | CRYSTAL_32X13 | Component family was inferred, but package size was not. |
| RESET0 | SW_SMDS | SW_SMD4 | PCB pad count or mounting type conflicts with the inferred part. |
| SCL0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| SDA0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| U1 | UNO_ISP | UNO_ISP | No supported OOMP component family could be inferred. |
| UNK0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK1 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK2 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK3 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK3V3 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK4 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK5 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK5V0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK6 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK7 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK8 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK9 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK10 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK11 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK12 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| UNK13 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |
| VIN0 | 1,6/0,8 | 1,6_0,8 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/CANdiy-Shield)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [can](../../navigation/board_pattern/interface/can/README.md) / [example_0006](../board_pattern_interface_can/example/example_0006/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="CANdiy-FD-Shield_v11 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0544/README.md) · [CAN](../interface_industrial_can/example/example_0008/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0853/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0952/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0945/README.md) |

[UNO and test pads](#circuit-1) | [MCP2517FD controller](#circuit-2) | [MCP2562FD bus driver](#circuit-3) | [Two CAN sockets](#circuit-4) | [Power and GPIO LEDs](#circuit-5)

<a name="circuit-1"></a>
### UNO and test pads · U1 · UNO_ISP

| Circuit and taxonomy | Components |
|---|---|
| [B1 · UNO and test pads · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [arduino_shield](../../navigation/functional_block/connector/arduino_shield/README.md) / [example_0021](../functional_block_connector_arduino_shield/example/example_0021/README.md) | U1 UNO_ISP (unmatched) · RESET0 SW_SMDS (unmatched) · UNK0 1,6/0,8 (unmatched) · UNK1 1,6/0,8 (unmatched) · UNK2 1,6/0,8 (unmatched) · UNK3 1,6/0,8 (unmatched) · UNK4 1,6/0,8 (unmatched) · UNK5 1,6/0,8 (unmatched) · UNK6 1,6/0,8 (unmatched) · UNK7 1,6/0,8 (unmatched) · UNK8 1,6/0,8 (unmatched) · UNK9 1,6/0,8 (unmatched) · UNK10 1,6/0,8 (unmatched) · UNK11 1,6/0,8 (unmatched) · UNK12 1,6/0,8 (unmatched) · UNK13 1,6/0,8 (unmatched) · SDA0 1,6/0,8 (unmatched) · SCL0 1,6/0,8 (unmatched) · A0 1,6/0,8 (unmatched) · A1 1,6/0,8 (unmatched) · A2 1,6/0,8 (unmatched) · A3 1,6/0,8 (unmatched) · A4 1,6/0,8 (unmatched) · A5 1,6/0,8 (unmatched) · AREF0 1,6/0,8 (unmatched) · VIN0 1,6/0,8 (unmatched) · GND0 1,6/0,8 (unmatched) · GND.0 1,6/0,8 (unmatched) · UNK3V3 1,6/0,8 (unmatched) · UNK5V0 1,6/0,8 (unmatched) |

<a name="circuit-2"></a>
### MCP2517FD controller · IC1 · MCP2517FDT-H/SL

| Circuit and taxonomy | Components |
|---|---|
| [B2 · MCP2517FD controller · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can_bus](../../navigation/functional_block/communication/can_bus/README.md) / [example_0004](../functional_block_communication_can_bus/example/example_0004/README.md)<br>↳ Local bypass · C3 100n · VIO to GND<br>↳ Local bypass · C4 2u · VIO to GND | IC1 MCP2517FDT-H/SL (unmatched) · Q1 20MHz (unmatched) · [C3 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · C4 2u (unmatched) · JP4 SJ2W (unmatched) |

<a name="circuit-3"></a>
### MCP2562FD bus driver · IC3 · MCP2562FDT-E/SN

| Circuit and taxonomy | Components |
|---|---|
| [B3 · MCP2562FD bus driver · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [can_bus](../../navigation/functional_block/communication/can_bus/README.md) / [example_0005](../functional_block_communication_can_bus/example/example_0005/README.md)<br>↳ Local bypass · C1 100n · 5V to GND<br>↳ Local bypass · C2 2u · 5V to GND | IC3 MCP2562FDT-E/SN (unmatched) · [C1 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · C2 2u (unmatched) · [R2 100k](https://oom.lt/electronic_resistor_0402_100000_ohm) |

<a name="circuit-4"></a>
### Two CAN sockets · CAN1 · RJ45-6L-B

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Two CAN sockets · CAN1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [rj45](../../navigation/functional_block/connector/rj45/README.md) / [example_0004](../functional_block_connector_rj45/example/example_0004/README.md) | CAN1 RJ45-6L-B (unmatched) · CAN2 RJ45-6L-B (unmatched) · JP1 JP1E (unmatched) · JP2 JP1E (unmatched) · JP3 JP1E (unmatched) · D1 D_SCHOTTKY-SOD323 (unmatched) · [R1 120](https://oom.lt/electronic_resistor_0603_120_ohm) |

<a name="circuit-5"></a>
### Power and GPIO LEDs · PWR0 · LEDCHIPLED_0603

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and GPIO LEDs · PWR0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0444](../functional_block_indicator_status/example/example_0444/README.md) | [PWR0 LEDCHIPLED_0603](https://oom.lt/electronic_led_0603) · [D2 LEDCHIPLED_0603](https://oom.lt/electronic_led_0603) · [D3 LEDCHIPLED_0603](https://oom.lt/electronic_led_0603) · [R4 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R5 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · [R6 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) |

### Circuit diagrams

[UNO and test pads](oomp_normalized/presentation/modules/B1.svg) · [MCP2517FD controller](oomp_normalized/presentation/modules/B2.svg) · [MCP2562FD bus driver](oomp_normalized/presentation/modules/B3.svg) · [Two CAN sockets](oomp_normalized/presentation/modules/B4.svg) · [Power and GPIO LEDs](oomp_normalized/presentation/modules/B5.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [CAN](oomp_normalized/presentation/classifications/interface_industrial_can.svg)

[Source at dfb510d6ae](https://github.com/watterott/CANdiy-Shield/tree/dfb510d6aec1f4a90e8656ec233e026f06b97331) · [Source manifest](../../config/part_details/oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 10 placements, 0 missing models and 0 placements to review. 41 footprints remain unmatched.

Original design from [watterott/CANdiy-Shield](https://github.com/watterott/CANdiy-Shield). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CAN FD shield with an SPI controller, bus transceiver and two parallel RJ45 connectors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 144 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify the VIO setting, cable pinout, termination and power jumpers before connecting a bus.
<!-- catalogue-blocks:end -->

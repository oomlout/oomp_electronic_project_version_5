# Dual RS-232 adapter 1 REV0

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **13 of 18 eligible references (72.2%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 18 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C6, C7 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C8, C9, C10 | 6 | [`electronic_capacitor_0805_470_nano_farad`](https://oom.lt/electronic_capacitor_0805_470_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | COM1 | Connector_Dsub:DSUB-9_Male_Horizontal_P2.77x2.84mm_EdgePinOffset7.70mm_Housed_MountingHolesOffset9.12mm | No supported OOMP component family could be inferred. |
| J2 | Conn_01x10 | Connector_PinSocket_2.54mm:PinSocket_1x10_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J4 | COM2 | Connector_Dsub:DSUB-9_Female_Horizontal_P2.77x2.84mm_EdgePinOffset7.70mm_Housed_MountingHolesOffset9.12mm | No supported OOMP component family could be inferred. |
| U1 | MAX3232 | Package_SO:SOP-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | MAX3232 | Package_SO:SOP-16_3.9x9.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/DangerousPrototypes/BusPirate5-hardware)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [rs232](../../navigation/board_pattern/interface/rs232/README.md) / [example_0005](../board_pattern_interface_rs232/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Dual RS-232 adapter 1 REV0 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0535/README.md) |
| [Connector standard](../connector_standard/README.md) | [Bus Pirate 10-pin](../connector_standard_expansion_bus_pirate/example/example_0001/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0838/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0935/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0930/README.md) |

[UART headers](#circuit-1) | [DTE transceiver](#circuit-2) | [DCE transceiver](#circuit-3) | [DE9 plug](#circuit-4) | [DE9 socket](#circuit-5) | [Power indicator](#circuit-6)

<a name="circuit-1"></a>
### UART headers · J3 · 10 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · UART headers · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0001](../functional_block_connector_header_power_data/example/example_0001/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md)<br>J4 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J3 Conn_01x10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) · J4 Conn_01x10 (unmatched) |

<a name="circuit-2"></a>
### DTE transceiver · U1 · MAX3232

| Circuit and taxonomy | Components |
|---|---|
| [B2 · DTE transceiver · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs232](../../navigation/functional_block/communication/rs232/README.md) / [max3232](../../navigation/functional_block/communication/rs232/max3232/README.md) / [example_0001](../functional_block_communication_rs232_max3232/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VOUT to GND | U1 MAX3232 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C3 0.47uF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) · [C4 0.47uF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) · [C5 0.47uF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) |

<a name="circuit-3"></a>
### DCE transceiver · U2 · MAX3232

| Circuit and taxonomy | Components |
|---|---|
| [B3 · DCE transceiver · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [rs232](../../navigation/functional_block/communication/rs232/README.md) / [max3232](../../navigation/functional_block/communication/rs232/max3232/README.md) / [example_0001](../functional_block_communication_rs232_max3232/example/example_0001/README.md)<br>↳ Local bypass · C7 0.1uF · VOUT to GND | U2 MAX3232 (unmatched) · [C7 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C6 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C9 0.47uF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) · [C8 0.47uF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) · [C10 0.47uF](https://oom.lt/electronic_capacitor_0805_470_nano_farad) |

<a name="circuit-4"></a>
### DE9 plug · J1 · COM1

| Circuit and taxonomy | Components |
|---|---|
| [B4 · DE9 plug · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [serial](../../navigation/functional_block/connector/serial/README.md) / [de9](../../navigation/functional_block/connector/serial/de9/README.md) / [example_0001](../functional_block_connector_serial_de9/example/example_0001/README.md) | J1 COM1 (unmatched) |

<a name="circuit-5"></a>
### DE9 socket · J2 · COM2

| Circuit and taxonomy | Components |
|---|---|
| [B5 · DE9 socket · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [serial](../../navigation/functional_block/connector/serial/README.md) / [de9](../../navigation/functional_block/connector/serial/de9/README.md) / [example_0002](../functional_block_connector_serial_de9/example/example_0002/README.md) | J2 COM2 (unmatched) |

<a name="circuit-6"></a>
### Power indicator · D2 · LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power indicator · D2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0378](../functional_block_indicator_status_power/example/example_0378/README.md) | [D2 LED](https://oom.lt/electronic_led_0805) · [R2 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

### Circuit diagrams

[UART headers](oomp_normalized/presentation/modules/B1.svg) · [DTE transceiver](oomp_normalized/presentation/modules/B2.svg) · [DCE transceiver](oomp_normalized/presentation/modules/B3.svg) · [DE9 plug](oomp_normalized/presentation/modules/B4.svg) · [DE9 socket](oomp_normalized/presentation/modules/B5.svg) · [Power indicator](oomp_normalized/presentation/modules/B6.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Bus Pirate 10-pin](oomp_normalized/presentation/classifications/connector_standard_expansion_bus_pirate.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at acb9cd667c](https://github.com/DangerousPrototypes/BusPirate5-hardware/tree/acb9cd667ce608e7eb560a663938787343b424c4) · [Source manifest](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 13 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [DangerousPrototypes/BusPirate5-hardware](https://github.com/DangerousPrototypes/BusPirate5-hardware). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.TXT](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/original/upstream/1-LICENSE.TXT)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 translates UART1 to the DTE connector and U2 translates UART0 to DCE. The schematic and PCB swap J2 and J4. PCB references are shown here.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 96 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The two connector UUIDs and footprint types establish the alias. Confirm serial levels before connecting hardware.
<!-- catalogue-blocks:end -->

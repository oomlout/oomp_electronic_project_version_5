# Hardware/BusPirate-v3.6a

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 38 eligible references (71.1%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 48 footprints. The last render placed 23 component models. Check model coverage for R1, U5, J1, U3, R12, R5, U1, R8, R2, U6, U4, R3, U2, JP1. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6, C10, C11 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4, C7, C8, C9 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| JP2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| L1 | 1 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| LED1, LED3, LED5, LED7 | 4 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| PCB1 | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| R1, R5, R8 | 3 | [`electronic_resistor_0603_0_27_ohm`](https://oom.lt/electronic_resistor_0603_0_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| R4, R6, R7, R9 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R10, R11 | 2 | [`electronic_resistor_0603_2000_ohm`](https://oom.lt/electronic_resistor_0603_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | USB-MINIB-5PIN | USB-MINIB | No supported OOMP component family could be inferred. |
| JP1 | M05X2SHD_SMD | 2X5-SHROUDED_SMD | No supported OOMP component family could be inferred. |
| R2 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| R3 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| R12 | 10k | 4XARRAY | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | MIC5205 3V3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | MIC5205 3V3 | SOT23-5 | No supported OOMP component family could be inferred. |
| U3 | PIC24FJ64GA002 | SSOP28 | No supported OOMP component family could be inferred. |
| U4 | MIC5205 5V0 | SOT23-5 | No supported OOMP component family could be inferred. |
| U5 | FT232RL-BASICSSOP | SSOP28DB | No supported OOMP component family could be inferred. |
| U6 | 4066 | TSSOP14 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Bus_Pirate)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [bus_adapter](../../navigation/board_pattern/interface/bus_adapter/README.md) / [example_0001](../board_pattern_interface_bus_adapter/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Bus Piratea modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0112/README.md) · [USB data](../interface_digital_usb/example/example_0076/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0060/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0191/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0128/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0197/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0172/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Resistor network](#circuit-1) | [Microcontroller](#circuit-2) | [Linear regulator](#circuit-3) | [Linear regulator](#circuit-4) | [Linear regulator](#circuit-5) | [Capacitor](#circuit-6) | [Rail bias](#circuit-7) | [Resistor](#circuit-8) | [Switch](#circuit-9) | [Usb uart](#circuit-10) | [Power and data header](#circuit-11) | [GPIO header](#circuit-12) | [USB](#circuit-13) | [Status](#circuit-14) | [VCC rail bypass](#circuit-15) | [5V rail bypass](#circuit-16) | [Ferrite](#circuit-17)

<a name="circuit-1"></a>
### Resistor network · 3 × 10k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Resistor network · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0341](../functional_block_configuration_resistor_network/example/example_0341/README.md) | R12 10k (unmatched) |
| [B2 · Resistor network · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0342](../functional_block_configuration_resistor_network/example/example_0342/README.md) | R2 10k (unmatched) |
| [B3 · Resistor network · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [resistor_network](../../navigation/functional_block/configuration/resistor_network/README.md) / [example_0343](../functional_block_configuration_resistor_network/example/example_0343/README.md) | R3 10k (unmatched) |

<a name="circuit-2"></a>
### Microcontroller · U3 · PIC24FJ64GA002

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Microcontroller · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [pic24](../../navigation/functional_block/controller/microcontroller/pic24/README.md) / [example_0002](../functional_block_controller_microcontroller_pic24/example/example_0002/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND<br>↳ Local bypass · C2 0.1uF · VCC to GND | U3 PIC24FJ64GA002 (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-3"></a>
### Linear regulator · U1 · MIC5205 3V3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Linear regulator · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0002](../functional_block_power_supply_linear_regulator_mic5205/example/example_0002/README.md) | U1 MIC5205 3V3 (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U2 · MIC5205 3V3

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0003](../functional_block_power_supply_linear_regulator_mic5205/example/example_0003/README.md) | U2 MIC5205 3V3 (unmatched) |

<a name="circuit-5"></a>
### Linear regulator · U4 · MIC5205 5V0

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [mic5205](../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) / [example_0004](../functional_block_power_supply_linear_regulator_mic5205/example/example_0004/README.md)<br>↳ Input bypass · C4 10uF · 5V to GND | U4 MIC5205 5V0 (unmatched) · [C4 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-6"></a>
### Capacitor · 4 × 10uF · 0.1uF

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Capacitor · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0936](../functional_block_analog_capacitor/example/example_0936/README.md) | [C11 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B9 · Capacitor · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0940](../functional_block_analog_capacitor/example/example_0940/README.md) | [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B10 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0937](../functional_block_analog_capacitor/example/example_0937/README.md) | [C7 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B11 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0938](../functional_block_analog_capacitor/example/example_0938/README.md) | [C8 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |
| [B12 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0939](../functional_block_analog_capacitor/example/example_0939/README.md) | [C9 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-7"></a>
### Rail bias · 3 × 0.27 · 2 × 1K + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1083](../functional_block_analog_rail_bias/example/example_1083/README.md) | [R1 0.27](https://oom.lt/electronic_resistor_0603_0_27_ohm) |
| [B14 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1084](../functional_block_analog_rail_bias/example/example_1084/README.md) | [R5 0.27](https://oom.lt/electronic_resistor_0603_0_27_ohm) |
| [B15 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1085](../functional_block_analog_rail_bias/example/example_1085/README.md) | [R8 0.27](https://oom.lt/electronic_resistor_0603_0_27_ohm) |
| [B16 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1086](../functional_block_analog_rail_bias/example/example_1086/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B17 · Rail bias · R6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1087](../functional_block_analog_rail_bias/example/example_1087/README.md) | [R6 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B18 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1088](../functional_block_analog_rail_bias/example/example_1088/README.md) | [R10 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

<a name="circuit-8"></a>
### Resistor · 2 × 1K · 2.0k

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Resistor · R7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0642](../functional_block_analog_resistor/example/example_0642/README.md) | [R7 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B20 · Resistor · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0643](../functional_block_analog_resistor/example/example_0643/README.md) | [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B21 · Resistor · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0644](../functional_block_analog_resistor/example/example_0644/README.md) | [R11 2.0k](https://oom.lt/electronic_resistor_0603_2000_ohm) |

<a name="circuit-9"></a>
### Switch · U6 · 4066

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Switch · U6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [switch](../../navigation/functional_block/analog/switch/README.md) / [example_0009](../functional_block_analog_switch/example/example_0009/README.md)<br>↳ Local bypass · C6 0.1uF · 5V to GND (inferred, 1.22 mm) | U6 4066 (unmatched) |
| [B37 · Local bypass for U6 (inferred) · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1170](../functional_block_power_supply_bypass/example/example_1170/README.md) | [C6 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### Usb uart · U5 · FT232RL-BASICSSOP

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B23 · Usb uart · U5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ft232](../../navigation/functional_block/communication/usb_uart/ft232/README.md) / [example_0005](../functional_block_communication_usb_uart_ft232/example/example_0005/README.md) | U5 FT232RL-BASICSSOP (unmatched) |

<a name="circuit-11"></a>
### Power and data header · JP2 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B24 · Power and data header · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1643](../functional_block_connector_header/example/example_1643/README.md)<br>JP2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP2 M05PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-12"></a>
### GPIO header · JP1 · 10 pads

| Circuit and taxonomy | Components |
|---|---|
| [B25 · GPIO header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [io](../../navigation/functional_block/connector/header/io/README.md) / [example_0004](../functional_block_connector_header_io/example/example_0004/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) | JP1 M05X2SHD_SMD (unmatched) |

<a name="circuit-13"></a>
### USB · J1 · USB-MINIB-5PIN

| Circuit and taxonomy | Components |
|---|---|
| [B26 · USB · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0221](../functional_block_connector_usb/example/example_0221/README.md) | J1 USB-MINIB-5PIN (unmatched) |

<a name="circuit-14"></a>
### Status · 4 × DNP · 4 × RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Status · LED2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0371](../functional_block_indicator_status/example/example_0371/README.md) | LED2 DNP (unmatched) |
| [B28 · Status · LED4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0372](../functional_block_indicator_status/example/example_0372/README.md) | LED4 DNP (unmatched) |
| [B29 · Status · LED6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0373](../functional_block_indicator_status/example/example_0373/README.md) | LED6 DNP (unmatched) |
| [B30 · Status · LED8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0374](../functional_block_indicator_status/example/example_0374/README.md) | LED8 DNP (unmatched) |
| [B31 · Status · LED1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0375](../functional_block_indicator_status/example/example_0375/README.md) | [LED1 RED](https://oom.lt/electronic_led_0603_red) |
| [B32 · Status · LED3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0376](../functional_block_indicator_status/example/example_0376/README.md) | [LED3 RED](https://oom.lt/electronic_led_0603_red) |
| [B33 · Status · LED5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0377](../functional_block_indicator_status/example/example_0377/README.md) | [LED5 RED](https://oom.lt/electronic_led_0603_red) |
| [B34 · Status · LED7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0378](../functional_block_indicator_status/example/example_0378/README.md) | [LED7 RED](https://oom.lt/electronic_led_0603_red) |

<a name="circuit-15"></a>
### VCC rail bypass · C10 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B35 · VCC rail bypass · C10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0982](../functional_block_power_supply_bypass/example/example_0982/README.md) | [C10 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-16"></a>
### 5V rail bypass · C5 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B36 · 5V rail bypass · C5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1170](../functional_block_power_supply_bypass/example/example_1170/README.md) | [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-17"></a>
### Ferrite · L1 · 1A Ferrite

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Ferrite · L1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=347e59&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [ferrite](../../navigation/functional_block/power_supply/ferrite/README.md) / [example_0132](../functional_block_power_supply_ferrite/example/example_0132/README.md) | [L1 1A Ferrite](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U5 handles USB serial for U3. U6 switches VEXTERN pull-ups. SW3V3 and SW5V0 have separate regulators.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

38 blocks · 180 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP2](oomp_normalized/presentation/functional_blocks.html#B24) | PIC programming | PGC, PGD and MCLR reach U3 with target VCC and ground. |
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | Probe bus | MOSI, MISO, CLK and CS are shared probe lines. Check ADC, VEXTERN and switched supply selection. |
<!-- catalogue-blocks:end -->

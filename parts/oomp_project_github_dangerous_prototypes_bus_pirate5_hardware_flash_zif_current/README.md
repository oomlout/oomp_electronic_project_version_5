# DIP flash ZIF 1 REV3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_flash_zif_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_flash_zif_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 8 eligible references (50.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 8 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_10_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_2000_ohm`](https://oom.lt/electronic_resistor_0805_2000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Conn_01x10 | Connector_PinSocket_2.54mm:PinSocket_1x10_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | ZIF SOCKET | Socket:DIP_Socket-16_W4.3_W5.08_W7.62_W10.16_W10.9_3M_216-3340-00-0602J | Component family was inferred, but package size was not. |
| SW1 | SW_SPDT | Button_Switch_SMD:SW_SPDT_PCM12 | No supported OOMP component family could be inferred. |
| SW2 | SW_SPDT | Button_Switch_SMD:SW_SPDT_PCM12 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/DangerousPrototypes/BusPirate5-hardware)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e25dbd) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_flash_zif_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [programming](../../navigation/board_pattern/programming/README.md) / [adapter](../../navigation/board_pattern/programming/adapter/README.md) / [example_0003](../board_pattern_programming_adapter/example/example_0003/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="DIP flash ZIF 1 REV3 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Connector standard](../connector_standard/README.md) | [Bus Pirate 10-pin](../connector_standard_expansion_bus_pirate/example/example_0008/README.md) |
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0850/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0949/README.md) |

[Host interface](#circuit-1) | [Chip supply selection](#circuit-2) | [VOUT indicator](#circuit-3) | [DIP socket interface](#circuit-4)

<a name="circuit-1"></a>
### Host interface · J1 · 10 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Host interface · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e25dbd&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [gpio](../../navigation/functional_block/connector/header/gpio/README.md) / [example_0014](../functional_block_connector_header_gpio/example/example_0014/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | J1 Conn_01x10 (unmatched) · [J2 Conn_01x10](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_10_pin) |

<a name="circuit-2"></a>
### Chip supply selection · SW1 · SW_SPDT

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Chip supply selection · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e25dbd&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [switch](../../navigation/functional_block/configuration/switch/README.md) / [example_0001](../functional_block_configuration_switch/example/example_0001/README.md) | SW1 SW_SPDT (unmatched) · SW2 SW_SPDT (unmatched) |

<a name="circuit-3"></a>
### VOUT indicator · D1 · LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · VOUT indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e25dbd&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0378](../functional_block_indicator_status_power/example/example_0378/README.md) | [D1 LED](https://oom.lt/electronic_led_0805) · [R1 2K](https://oom.lt/electronic_resistor_0805_2000_ohm) |

<a name="circuit-4"></a>
### DIP socket interface · J3 · ZIF SOCKET

| Circuit and taxonomy | Components |
|---|---|
| [B4 · DIP socket interface · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e25dbd&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [test_socket](../../navigation/functional_block/connector/test_socket/README.md) / [dip](../../navigation/functional_block/connector/test_socket/dip/README.md) / [example_0001](../functional_block_connector_test_socket_dip/example/example_0001/README.md) | J3 ZIF SOCKET (unmatched) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

### Circuit diagrams

[Host interface](oomp_normalized/presentation/modules/B1.svg) · [Chip supply selection](oomp_normalized/presentation/modules/B2.svg) · [VOUT indicator](oomp_normalized/presentation/modules/B3.svg) · [DIP socket interface](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Bus Pirate 10-pin](oomp_normalized/presentation/classifications/connector_standard_expansion_bus_pirate.svg)

[Source at acb9cd667c](https://github.com/DangerousPrototypes/BusPirate5-hardware/tree/acb9cd667ce608e7eb560a663938787343b424c4) · [Source manifest](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_flash_zif_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 4 footprints remain unmatched.

Original design from [DangerousPrototypes/BusPirate5-hardware](https://github.com/DangerousPrototypes/BusPirate5-hardware). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.TXT](../../config/part_details/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_flash_zif_current/original/upstream/1-LICENSE.TXT)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two switches select chip power and return. The serial bus reaches the socket directly.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 48 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

WP appears at the host headers. J3 has HOLD on multiple contacts. Check the socket pinout against the intended memory before use.
<!-- catalogue-blocks:end -->

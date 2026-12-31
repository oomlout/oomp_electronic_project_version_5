# goatgdo

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 23 eligible references (60.9%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 23 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R5, R6, R7, R8, R9 | 7 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_0805_5100_ohm`](https://oom.lt/electronic_resistor_0805_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$4, U$6 | 2 | [`mechanical_mounting_hole_2_1_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_1_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CR1 | LD1117ADT33TR | 8266_a1_bridge_v1:DPAK_STM | Component family was inferred, but package size was not. |
| IC3 | ESP-12E{slash}F | 8266_a1_bridge_v1:ESP-12E | No supported OOMP component family could be inferred. |
| J1 | KUSBX-SMT-CS-6-BTR | 8266_a1_bridge_v1:KUSBX-SMT-CS-6-BTR_KYC | No supported OOMP component family could be inferred. |
| J2 | Screw_Terminal_01x03 | TerminalBlock_MetzConnect:TerminalBlock_MetzConnect_Type011_RT05503HBWC_1x03_P5.00mm_Horizontal | No supported OOMP component family could be inferred. |
| J4 | ICSP | 8266_a1_bridge_v1:1X05 | No supported OOMP component family could be inferred. |
| Q1 | 2N7002 | Package_TO_SOT_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q2 | AO3400A | Package_TO_SOT_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| S1 | RST | 8266_a1_bridge_v1:TACTILE_SWITCH_PTH_6.0MM | No supported OOMP component family could be inferred. |
| S2 | FLASH | 8266_a1_bridge_v1:TACTILE_SWITCH_PTH_6.0MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Kaldek/rat-ratgdo)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e3066) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [controller](../../navigation/board_pattern/controller/README.md) / [example_0012](../board_pattern_controller/example/example_0012/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="goatgdo modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [UART](../interface_digital_uart/example/example_0534/README.md) |
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0928/README.md) |

[ESP-12E/F controller](#circuit-1) | [USB-C supply](#circuit-2) | [3.3 V regulator](#circuit-3) | [Flash and reset](#circuit-4) | [Door opener connection](#circuit-5) | [Input divider](#circuit-6) | [Terminal 2 interface](#circuit-7)

<a name="circuit-1"></a>
### ESP-12E/F controller · IC3 · ESP-12E/F

| Circuit and taxonomy | Components |
|---|---|
| [B1 · ESP-12E/F controller · IC3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e3066&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [esp8266](../../navigation/functional_block/controller/microcontroller/esp8266/README.md) / [example_0007](../functional_block_controller_microcontroller_esp8266/example/example_0007/README.md)<br>↳ Local bypass · C4 100nF · 3.3V to GND | IC3 ESP-12E/F (unmatched) · [R5 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R6 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [C4 100nF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-2"></a>
### USB-C supply · J1 · KUSBX-SMT-CS-6-BTR

| Circuit and taxonomy | Components |
|---|---|
| [B2 · USB-C supply · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e3066&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_c](../../navigation/functional_block/connector/usb/type_c/README.md) / [example_0021](../functional_block_connector_usb_type_c/example/example_0021/README.md) | J1 KUSBX-SMT-CS-6-BTR (unmatched) · [R2 5.1k](https://oom.lt/electronic_resistor_0805_5100_ohm) · [R3 5.1k](https://oom.lt/electronic_resistor_0805_5100_ohm) |

<a name="circuit-3"></a>
### 3.3 V regulator · CR1 · LD1117ADT33TR

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 3.3 V regulator · CR1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e3066&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [regulator](../../navigation/functional_block/power_supply/regulator/README.md) / [example_0019](../functional_block_power_supply_regulator/example/example_0019/README.md) | CR1 LD1117ADT33TR (unmatched) · [C2 100nF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) · [C3 10uF](https://oom.lt/electronic_capacitor_0805_10_micro_farad) |

<a name="circuit-4"></a>
### Flash and reset · J4 · ICSP

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Flash and reset · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e3066&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0031](../functional_block_programming_boot/example/example_0031/README.md) | J4 ICSP (unmatched) · [R7 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · S1 RST (unmatched) · S2 FLASH (unmatched) |

<a name="circuit-5"></a>
### Door opener connection · J2 · Screw_Terminal_01x03

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Door opener connection · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e3066&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0262](../functional_block_connector_terminal/example/example_0262/README.md) | J2 Screw_Terminal_01x03 (unmatched) |

<a name="circuit-6"></a>
### Input divider · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Input divider · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e3066&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [divider](../../navigation/functional_block/analog/divider/README.md) / [example_0002](../functional_block_analog_divider/example/example_0002/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R8 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-7"></a>
### Terminal 2 interface · Q1 · 2N7002

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Terminal 2 interface · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1e3066&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [interface](../../navigation/functional_block/interface/README.md) / [transistor](../../navigation/functional_block/interface/transistor/README.md) / [example_0001](../functional_block_interface_transistor/example/example_0001/README.md) | Q1 2N7002 (unmatched) · Q2 AO3400A (unmatched) · [R4 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) · [R9 10k](https://oom.lt/electronic_resistor_0805_10000_ohm) |

### Circuit diagrams

[ESP-12E/F controller](oomp_normalized/presentation/modules/B1.svg) · [USB-C supply](oomp_normalized/presentation/modules/B2.svg) · [3.3 V regulator](oomp_normalized/presentation/modules/B3.svg) · [Flash and reset](oomp_normalized/presentation/modules/B4.svg) · [Door opener connection](oomp_normalized/presentation/modules/B5.svg) · [Input divider](oomp_normalized/presentation/modules/B6.svg) · [Terminal 2 interface](oomp_normalized/presentation/modules/B7.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 207e711ccc](https://github.com/Kaldek/rat-ratgdo/tree/207e711ccc8cb5bb14d07b7a9d460626316410af) · [Source manifest](../../config/part_details/oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 12 placements, 0 missing models and 0 placements to review. 9 footprints remain unmatched.

Original design from [Kaldek/rat-ratgdo](https://github.com/Kaldek/rat-ratgdo). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_kaldek_rat_ratgdo_goatgdo_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An ESP8266 board interfaces to a door opener through a voltage divider and a two-transistor circuit. The USB-C connection supplies power.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 73 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the terminal voltages and device orientation against the target opener. Neither firmware nor the external device was tested.
<!-- catalogue-blocks:end -->

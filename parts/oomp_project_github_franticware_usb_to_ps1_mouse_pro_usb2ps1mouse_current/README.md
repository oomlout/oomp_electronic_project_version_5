# usb2ps1mouse

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_franticware_usb_to_ps1_mouse_pro_usb2ps1mouse_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_franticware_usb_to_ps1_mouse_pro_usb2ps1mouse_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 9 eligible references (44.4%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 9 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | MountingHole | MountingHole:MountingHole_3.7mm | Component family was inferred, but package size was not. |
| J1 | Conn_01x09_Pin | PS1:Controller_THT90 | Component family was inferred, but package size was not. |
| J2 | USB_A | usb2ps1mouse-specific:USB_A_Sunken | No supported OOMP component family could be inferred. |
| U1 | RP2040-Zero | RP2040_Board:RP2040-Zero | No supported OOMP component family could be inferred. |
| U3 | AMS1117-5.0 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Franticware/usb-to-ps1-mouse-pro)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60e06) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_franticware_usb_to_ps1_mouse_pro_usb2ps1mouse_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [interface](../../navigation/board_pattern/interface/README.md) / [usb_host](../../navigation/board_pattern/interface/usb_host/README.md) / [example_0004](../board_pattern_interface_usb_host/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="usb2ps1mouse modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [USB data](../interface_digital_usb/example/example_0369/README.md) |
| [Component role](../component_role/README.md) | [USB receptacle](../component_role_connector_usb_receptacle/example/example_0283/README.md) |

[RP2040-Zero module](#circuit-1) | [USB host socket](#circuit-2) | [PlayStation port](#circuit-3) | [USB power regulator](#circuit-4)

<a name="circuit-1"></a>
### RP2040-Zero module · U1 · RP2040-Zero

| Circuit and taxonomy | Components |
|---|---|
| [B1 · RP2040-Zero module · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60e06&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [microcontroller](../../navigation/functional_block/controller/microcontroller/README.md) / [rp2040](../../navigation/functional_block/controller/microcontroller/rp2040/README.md) / [example_0031](../functional_block_controller_microcontroller_rp2040/example/example_0031/README.md) | U1 RP2040-Zero (unmatched) · J3 Conn_01x02 (unmatched) · J4 Conn_01x02 (unmatched) |

<a name="circuit-2"></a>
### USB host socket · J2 · USB_A

| Circuit and taxonomy | Components |
|---|---|
| [B2 · USB host socket · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60e06&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [type_a](../../navigation/functional_block/connector/usb/type_a/README.md) / [example_0004](../functional_block_connector_usb_type_a/example/example_0004/README.md) | J2 USB_A (unmatched) · [R1 22R](https://oom.lt/electronic_resistor_0603_22_ohm) · [R2 22R](https://oom.lt/electronic_resistor_0603_22_ohm) |

<a name="circuit-3"></a>
### PlayStation port · J1 · 9 pads

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · PlayStation port · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60e06&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [data](../../navigation/functional_block/connector/header/data/README.md) / [example_0005](../functional_block_connector_header_data/example/example_0005/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) | J1 Conn_01x09_Pin (unmatched) |

<a name="circuit-4"></a>
### USB power regulator · U3 · AMS1117-5.0

| Circuit and taxonomy | Components |
|---|---|
| [B4 · USB power regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a60e06&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [regulator](../../navigation/functional_block/power_supply/regulator/README.md) / [example_0013](../functional_block_power_supply_regulator/example/example_0013/README.md) | U3 AMS1117-5.0 (unmatched) · [C1 10u/16V](https://oom.lt/electronic_capacitor_1206_10_micro_farad) · [C2 10u/16V](https://oom.lt/electronic_capacitor_1206_10_micro_farad) |

### Circuit diagrams

[RP2040-Zero module](oomp_normalized/presentation/modules/B1.svg) · [USB host socket](oomp_normalized/presentation/modules/B2.svg) · [PlayStation port](oomp_normalized/presentation/modules/B3.svg) · [USB power regulator](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg)

[Source at 52dc55e40f](https://github.com/Franticware/usb-to-ps1-mouse-pro/tree/52dc55e40ff131f8ae9213c2c0ff6e7f68f99ae1) · [Source manifest](../../config/part_details/oomp_project_github_franticware_usb_to_ps1_mouse_pro_usb2ps1mouse_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 4 footprints remain unmatched.

Original design from [Franticware/usb-to-ps1-mouse-pro](https://github.com/Franticware/usb-to-ps1-mouse-pro). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_franticware_usb_to_ps1_mouse_pro_usb2ps1mouse_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_franticware_usb_to_ps1_mouse_pro_usb2ps1mouse_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_franticware_usb_to_ps1_mouse_pro_usb2ps1mouse_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

An RP2040-Zero module connects the USB mouse socket to the PlayStation controller port. VMOT supplies the 5 V regulator.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 52 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the J3 and J4 configuration. Translation firmware and operation have not been tested.
<!-- catalogue-blocks:end -->

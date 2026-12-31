# CAM-M8Q-Breakout_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_cam_m8_q_breakout_cam_m8_q_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_cam_m8_q_breakout_cam_m8_q_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 12 eligible references (33.3%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_0_ohm`](https://oom.lt/electronic_resistor_0402_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | SMTU1225LF | BAT-SMTU1225LF | No supported OOMP component family could be inferred. |
| GPS0 | CAM-M8Q | CAM-M8Q | No supported OOMP component family could be inferred. |
| IN0 | RF_In | U.FL | No supported OOMP component family could be inferred. |
| J1 | MA06-1 | MA06-1 | No supported OOMP component family could be inferred. |
| J2 | MA06-1 | MA06-1 | No supported OOMP component family could be inferred. |
| OUT0 | RF_Out | U.FL | No supported OOMP component family could be inferred. |
| R1 | nc | C0402 | The component value could not be normalized into an OOMP ID. |
| R2 | nc | C0402 | The component value could not be normalized into an OOMP ID. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/CAM-M8Q-Breakout)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=266fb4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_watterott_cam_m8_q_breakout_cam_m8_q_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [gnss](../../navigation/board_pattern/gnss/README.md) / [example_0043](../board_pattern_gnss/example/example_0043/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="CAM-M8Q-Breakout_v10 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1043/README.md) · [UART](../interface_digital_uart/example/example_0541/README.md) |

[CAM-M8Q receiver](#circuit-1) | [Backup supply](#circuit-2) | [Host and timing](#circuit-3) | [RF signal path](#circuit-4)

<a name="circuit-1"></a>
### CAM-M8Q receiver · GPS0 · CAM-M8Q

| Circuit and taxonomy | Components |
|---|---|
| [B1 · CAM-M8Q receiver · GPS0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=266fb4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [radio](../../navigation/functional_block/radio/README.md) / [gnss](../../navigation/functional_block/radio/gnss/README.md) / [example_0001](../functional_block_radio_gnss/example/example_0001/README.md) | GPS0 CAM-M8Q (unmatched) · [C1 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C3 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · VCC-VIO0 JUMPER2-0603-NC (unmatched) · D_SEL0 JUMPER2-0603-NC (unmatched) |

<a name="circuit-2"></a>
### Backup supply · BAT0 · SMTU1225LF

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Backup supply · BAT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=266fb4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [battery](../../navigation/functional_block/connector/battery/README.md) / [example_0083](../functional_block_connector_battery/example/example_0083/README.md) | BAT0 SMTU1225LF (unmatched) |

<a name="circuit-3"></a>
### Host and timing · J1 · 6 pads · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Host and timing · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=266fb4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [power_data](../../navigation/functional_block/connector/header/power_data/README.md) / [example_0052](../functional_block_connector_header_power_data/example/example_0052/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J1 MA06-1 (unmatched) · J2 MA06-1 (unmatched) |

<a name="circuit-4"></a>
### RF signal path · IN0 · RF_In

| Circuit and taxonomy | Components |
|---|---|
| [B4 · RF signal path · IN0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=266fb4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [rf](../../navigation/functional_block/connector/rf/README.md) / [example_0023](../functional_block_connector_rf/example/example_0023/README.md) | IN0 RF_In (unmatched) · OUT0 RF_Out (unmatched) · R1 nc (unmatched) · R2 nc (unmatched) · [R3 0](https://oom.lt/electronic_resistor_0402_0_ohm) |

### Circuit diagrams

[CAM-M8Q receiver](oomp_normalized/presentation/modules/B1.svg) · [Backup supply](oomp_normalized/presentation/modules/B2.svg) · [Host and timing](oomp_normalized/presentation/modules/B3.svg) · [RF signal path](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 8a38b3b679](https://github.com/watterott/CAM-M8Q-Breakout/tree/8a38b3b679b355d963e4c16aeb7896612da2d831) · [Source manifest](../../config/part_details/oomp_project_github_watterott_cam_m8_q_breakout_cam_m8_q_breakout_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 4 placements, 0 missing models and 0 placements to review. 8 footprints remain unmatched.

Original design from [watterott/CAM-M8Q-Breakout](https://github.com/watterott/CAM-M8Q-Breakout). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_cam_m8_q_breakout_cam_m8_q_breakout_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

CAM-M8Q satellite receiver with backup power and selectable RF path.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 65 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the RF link resistors and interface straps against the intended operating mode.
<!-- catalogue-blocks:end -->

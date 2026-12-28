# Revision A/nand-cat

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_nandcat_nand_cat_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_nandcat_nand_cat_current/data/interactivehtmlbom/ibom.html) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **6 of 11 eligible references (54.5%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 12 footprints. The last render placed 6 component models. Check model coverage for D1, Q1, Q2, SW1, SW2.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R4 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3, R5 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LED | LED_THT:LED_D3.0mm | Component family was inferred, but package size was not. |
| Q1 | BC847B | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | BC847B | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| SW1 | SW_Push | Button_Switch_SMD:SW_SPST_B3S-1000 | No supported OOMP component family could be inferred. |
| SW2 | SW_Push | Button_Switch_SMD:SW_SPST_B3S-1000 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that not applicable: PCB-only source project. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **58 DRC violations** (1 errors and 57 warnings) and **0 unconnected items**. 6 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/electrolama/nandcat)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_nandcat_nand_cat_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [unclassified](../../navigation/board_pattern/unclassified/README.md) / [pcb_only](../../navigation/board_pattern/unclassified/pcb_only/README.md) / [example_0014](../board_pattern_unclassified_pcb_only/example/example_0014/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="NAND Cat modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0285/README.md) |
| [Component role](../component_role/README.md) | [Indicator LED](../component_role_indicator_led/example/example_0249/README.md) |

**Still to verify** · Obtain the matching schematic for the recorded upstream design and compare every terminal group.

[Status](#circuit-1) | [GPIO header](#circuit-2) | [Transistor](#circuit-3) | [Rail bias](#circuit-4) | [Resistor](#circuit-5) | [Switch](#circuit-6)

<a name="circuit-1"></a>
### Status · D1 · LED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Status · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [example_0359](../functional_block_indicator_status/example/example_0359/README.md) | D1 LED (unmatched) |

<a name="circuit-2"></a>
### GPIO header · J1 · 2 × 3 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B2 · GPIO header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_1281](../functional_block_connector_header/example/example_1281/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | [J1 Conn_02x03_Odd_Even](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) |

<a name="circuit-3"></a>
### Transistor · 2 × BC847B

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Transistor · Q1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0119](../functional_block_analog_transistor/example/example_0119/README.md) | Q1 BC847B (unmatched) |
| [B4 · Transistor · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [transistor](../../navigation/functional_block/analog/transistor/README.md) / [example_0120](../functional_block_analog_transistor/example/example_0120/README.md) | Q2 BC847B (unmatched) |

<a name="circuit-4"></a>
### Rail bias · 2 × 100K · 1K

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0742](../functional_block_analog_rail_bias/example/example_0742/README.md) | [R1 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B7 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0743](../functional_block_analog_rail_bias/example/example_0743/README.md) | [R3 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B9 · Rail bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0744](../functional_block_analog_rail_bias/example/example_0744/README.md) | [R5 100K](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-5"></a>
### Resistor · 2 × 1K

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Resistor · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0400](../functional_block_analog_resistor/example/example_0400/README.md) | [R2 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B8 · Resistor · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0401](../functional_block_analog_resistor/example/example_0401/README.md) | [R4 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-6"></a>
### Switch · 2 × SW_Push

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Switch · SW1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0430](../functional_block_input_switch/example/example_0430/README.md) | SW1 SW_Push (unmatched) |
| [B11 · Switch · SW2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4512f5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0431](../functional_block_input_switch/example/example_0431/README.md) | SW2 SW_Push (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Two BC847B devices, two switches and D1 are present. /SDA and /SCL labels alone do not establish an I2C device.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

11 blocks · 28 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Obtain the matching schematic for the recorded upstream design and compare every terminal group.
<!-- catalogue-blocks:end -->

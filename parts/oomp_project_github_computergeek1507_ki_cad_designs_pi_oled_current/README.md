# PiOled

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 8 eligible references (50.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 10 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | Raspberry_Pi_2_3 | Connector_PinSocket_2.54mm:PinSocket_2x20_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | OLED | Connector_PinSocket_2.54mm:PinSocket_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J4 | 5V_IN | TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2_1x02_P5.00mm_Horizontal | Component family was inferred, but package size was not. |
| J5 | EDM_RDS | Connector_USB:USB_A_Molex_67643_Horizontal | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/computergeek1507/KiCad_Designs)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8981b5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [adapter](../../navigation/board_pattern/adapter/README.md) / [display](../../navigation/board_pattern/adapter/display/README.md) / [example_0004](../board_pattern_adapter_display/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="PiOled modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_1039/README.md) |
| [Connector standard](../connector_standard/README.md) | [Raspberry Pi 40-pin](../connector_standard_expansion_raspberry_pi_40_pin/example/example_0031/README.md) |

[Raspberry Pi interface](#circuit-1) | [OLED header](#circuit-2) | [5 V input](#circuit-3) | [EDM RDS header](#circuit-4)

<a name="circuit-1"></a>
### Raspberry Pi interface · J1 · 2 × 20 · 2.54 mm

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Raspberry Pi interface · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8981b5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [gpio](../../navigation/functional_block/connector/header/gpio/README.md) / [example_0027](../functional_block_connector_header_gpio/example/example_0027/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [gpio](../../navigation/functional_block/connector/gpio/README.md) / [header](../../navigation/functional_block/connector/gpio/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | J1 Raspberry_Pi_2_3 (unmatched) |

<a name="circuit-2"></a>
### OLED header · J3 · OLED

This connector exposes the I²C clock and data lines.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · OLED header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8981b5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [i2c](../../navigation/functional_block/connector/i2c/README.md) / [header](../../navigation/functional_block/connector/i2c/header/README.md) / [example_0010](../functional_block_connector_i2c_header/example/example_0010/README.md) | J3 OLED (unmatched) · JP1 PIN_3_JMP (unmatched) · JP2 PIN_4_JMP (unmatched) · [R1 4.7K](https://oom.lt/electronic_resistor_0805_4700_ohm) · [R2 4.7K](https://oom.lt/electronic_resistor_0805_4700_ohm) |

<a name="circuit-3"></a>
### 5 V input · J4 · 5V_IN

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · 5 V input · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8981b5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0043](../functional_block_connector_power/example/example_0043/README.md) | J4 5V_IN (unmatched) |

<a name="circuit-4"></a>
### EDM RDS header · J5 · EDM_RDS

A header exposes board signals on a row or grid of contacts.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · EDM RDS header · J5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8981b5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [gpio](../../navigation/functional_block/connector/header/gpio/README.md) / [example_0028](../functional_block_connector_header_gpio/example/example_0028/README.md) | J5 EDM_RDS (unmatched) |

### Circuit diagrams

[Raspberry Pi interface](oomp_normalized/presentation/modules/B1.svg) · [OLED header](oomp_normalized/presentation/modules/B2.svg) · [5 V input](oomp_normalized/presentation/modules/B3.svg) · [EDM RDS header](oomp_normalized/presentation/modules/B4.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

[Raspberry Pi 40-pin](oomp_normalized/presentation/classifications/connector_standard_expansion_raspberry_pi_40_pin.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

[Source at 25471094fe](https://github.com/computergeek1507/KiCad_Designs/tree/25471094fe55dea8c2c92fec6965643d6dcf62db) · [Source manifest](../../config/part_details/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 2 placements, 0 missing models and 0 placements to review. 4 footprints remain unmatched.

Original design from [computergeek1507/KiCad_Designs](https://github.com/computergeek1507/KiCad_Designs). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The Raspberry Pi header routes I2C to a configurable OLED socket and two GPIO signals to an accessory header.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 61 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check JP1 and JP2 against the display pin order. The original uses distinct +3.3VP and +3V3 names.
<!-- catalogue-blocks:end -->

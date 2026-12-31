# BreadboardPowerSupply_v2

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_futureshocked_kicad_like_apro_project_1_breadboard_power_supply_breadboard_power_supply_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_futureshocked_kicad_like_apro_project_1_breadboard_power_supply_breadboard_power_supply_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **0 of 15 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | CP | Capacitor_THT:CP_Radial_D10.0mm_P5.00mm | Component family was inferred, but package size was not. |
| C2 | CP | Capacitor_THT:CP_Radial_D6.3mm_P2.50mm | Component family was inferred, but package size was not. |
| D1 | D | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D2 | D | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D3 | D | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| D4 | D | Diode_THT:D_DO-41_SOD81_P10.16mm_Horizontal | Component family was inferred, but package size was not. |
| DS5 | LED | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| DS6 | LED | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| J1 | Barrel_Jack_Switch | Connector_BarrelJack:BarrelJack_CUI_PJ-102AH_Horizontal | No supported OOMP component family could be inferred. |
| J2 | Conn_02x02_Odd_Even | Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Conn_02x02_Odd_Even | Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| R1 | R | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal | The component value could not be normalized into an OOMP ID. |
| R2 | R | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal | The component value could not be normalized into an OOMP ID. |
| SW1 | SW_DPDT_x2 | digikey-footprints:Switch_Slide_11.6x4mm_EG1218 | No supported OOMP component family could be inferred. |
| U1 | LM7805_TO220 | Package_TO_SOT_THT:TO-220-3_Vertical | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/futureshocked/KicadLikeAPro-Project-1-BreadboardPowerSupply)


<!-- square:start -->
## Inside the board

[board_pattern_power_converter_linear](../board_pattern_power_converter_linear/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Barrel input and bridge](oomp_normalized/presentation/modules/B1.svg) | [functional_block_power_supply_rectifier](../functional_block_power_supply_rectifier/README.md) | J1, D1, D2, D3, D4, C1 |
| [LM7805 regulator](oomp_normalized/presentation/modules/B2.svg) | [functional_block_power_supply_linear_regulator](../functional_block_power_supply_linear_regulator/README.md) | U1, C2, DS5, R1 |
| [Switched output](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_power](../functional_block_connector_power/README.md) | SW1, J2, J3, DS6, R2 |

[Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at f65bb0fbea](https://github.com/futureshocked/KicadLikeAPro-Project-1-BreadboardPowerSupply/tree/f65bb0fbea65addf6b35a963f8ddaca6ca131d32) · [Source manifest](../../config/part_details/oomp_project_github_futureshocked_kicad_like_apro_project_1_breadboard_power_supply_breadboard_power_supply_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 15 footprints remain unmatched.

Original design from [futureshocked/KicadLikeAPro-Project-1-BreadboardPowerSupply](https://github.com/futureshocked/KicadLikeAPro-Project-1-BreadboardPowerSupply). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_futureshocked_kicad_like_apro_project_1_breadboard_power_supply_breadboard_power_supply_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_futureshocked_kicad_like_apro_project_1_breadboard_power_supply_breadboard_power_supply_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The diode bridge feeds a fixed regulator. The two LEDs indicate voltage before and after the switch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 37 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The other breadboard design in this collection has two regulators and individual rail selectors. Check unspecified passive and diode values. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->

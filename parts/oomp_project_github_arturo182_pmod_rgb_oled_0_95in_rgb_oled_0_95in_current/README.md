# rgb_oled_0.95in

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_arturo182_pmod_rgb_oled_0_95in_rgb_oled_0_95in_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_arturo182_pmod_rgb_oled_0_95in_rgb_oled_0_95in_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **5 of 12 eligible references (41.7%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 14 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_1206_4_7_micro_farad`](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_510000_ohm`](https://oom.lt/electronic_resistor_0603_510000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | MBR0520LT1G | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| J1 | PMOD | Connector_PinHeader_2.54mm_Extra:PMODHeader_2x06_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| L1 | 10uH, 0.48A | Inductor_SMD:L_1210_3225Metric | No supported OOMP component family could be inferred. |
| R1 | 147k | Capacitor_SMD:C_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 13.3k | Capacitor_SMD:C_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | LMR62014 | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | UG-9664HDDAG01 | Display_Graphics_Extra:UG-9664HDDAG01 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/arturo182/pmod_rgb_oled_0.95in)


<!-- square:start -->
## Inside the board

[board_pattern_display_oled](../board_pattern_display_oled/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [UG-9664HDDAG01 OLED](oomp_normalized/presentation/modules/B1.svg) | [functional_block_display_oled](../functional_block_display_oled/README.md) | U2, R3, C4 |
| [Pmod interface](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_spi](../functional_block_connector_spi/README.md) | J1 |
| [LMR62014 boost converter](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_supply_boost](../functional_block_power_supply_boost/README.md) | U1, R1, R2, L1, D1, C1, C2, C3 |

[SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 4ea941c61a](https://github.com/arturo182/pmod_rgb_oled_0.95in/tree/4ea941c61aa86c28e7ba964b222716347af83c43) · [Source manifest](../../config/part_details/oomp_project_github_arturo182_pmod_rgb_oled_0_95in_rgb_oled_0_95in_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 5 placements, 0 missing models and 0 placements to review. 7 footprints remain unmatched.

Original design from [arturo182/pmod_rgb_oled_0.95in](https://github.com/arturo182/pmod_rgb_oled_0.95in). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_arturo182_pmod_rgb_oled_0_95in_rgb_oled_0_95in_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_arturo182_pmod_rgb_oled_0_95in_rgb_oled_0_95in_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A Pmod header connects an RGB OLED and controls its dedicated boost supply.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

3 blocks · 58 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm the legacy project settings and panel pin numbering before reuse. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->

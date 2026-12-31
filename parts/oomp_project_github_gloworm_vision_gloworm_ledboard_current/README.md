# ledboard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_gloworm_vision_gloworm_ledboard_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_gloworm_vision_gloworm_ledboard_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 31 eligible references (48.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6 | 4 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_0_3_ohm`](https://oom.lt/electronic_resistor_0805_0_3_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0402_180_ohm`](https://oom.lt/electronic_resistor_0402_180_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R7, R8 | 4 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | SBR3U30P1-7 | Diode_SMD:D_PowerDI-123 | Component family was inferred, but package size was not. |
| D2 | GRN | ledboard:LED_1W_3W_R8 | Component family was inferred, but package size was not. |
| D3 | GRN | ledboard:LED_1W_3W_R8 | Component family was inferred, but package size was not. |
| D4 | SBR3U30P1-7 | Diode_SMD:D_PowerDI-123 | Component family was inferred, but package size was not. |
| D5 | GRN | ledboard:LED_1W_3W_R8 | Component family was inferred, but package size was not. |
| D6 | GRN | ledboard:LED_1W_3W_R8 | Component family was inferred, but package size was not. |
| D7 | GRN | ledboard:LTST-S220 | Component family was inferred, but package size was not. |
| D8 | RED | ledboard:LTST-S220 | Component family was inferred, but package size was not. |
| J1 | LEFT | ledboard:PinHeader_1x02_P2.54mm_Vertical_RoundRect | Component family was inferred, but package size was not. |
| J2 | PWR_L | ledboard:PinHeader_1x02_P2.54mm_Vertical_RoundRect | Component family was inferred, but package size was not. |
| J3 | RIGHT | ledboard:PinHeader_1x02_P2.54mm_Vertical_RoundRect | Component family was inferred, but package size was not. |
| J4 | PWR_R | ledboard:PinHeader_1x02_P2.54mm_Vertical_RoundRect | Component family was inferred, but package size was not. |
| L1 | 33u | Inductor_SMD:L_1210_3225Metric | No supported OOMP component family could be inferred. |
| L2 | 33u | Inductor_SMD:L_1210_3225Metric | No supported OOMP component family could be inferred. |
| U1 | AL8860 | ledboard:TSOT-23-5_RoundRect | Component family was inferred, but package size was not. |
| U2 | AL8860 | ledboard:TSOT-23-5_RoundRect | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/gloworm-vision/gloworm)


<!-- square:start -->
## Inside the board

[board_pattern_lighting_led_driver](../board_pattern_lighting_led_driver/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Indicator](oomp_normalized/presentation/modules/B1.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | D7, R3 |
| [Indicator](oomp_normalized/presentation/modules/B2.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | D8, R4 |
| [Diode](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_diode](../functional_block_analog_diode/README.md) | D1 |
| [Diode](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_diode](../functional_block_analog_diode/README.md) | D4 |
| [Rail bias](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R1 |
| [Rail bias](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R2 |
| [Rail bias](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R5 |
| [Rail bias](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R6 |
| [Rail bias](oomp_normalized/presentation/modules/B9.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R7 |
| [Rail bias](oomp_normalized/presentation/modules/B10.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R8 |
| [Header](oomp_normalized/presentation/modules/B11.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B12.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J2 |
| [Header](oomp_normalized/presentation/modules/B13.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J4 |
| [Header](oomp_normalized/presentation/modules/B14.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J3 |
| [Status](oomp_normalized/presentation/modules/B15.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | U1 |
| [Status](oomp_normalized/presentation/modules/B16.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | U2 |
| [Status](oomp_normalized/presentation/modules/B17.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | D2 |
| [Status](oomp_normalized/presentation/modules/B18.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | D3 |
| [Status](oomp_normalized/presentation/modules/B19.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | D5 |
| [Status](oomp_normalized/presentation/modules/B20.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) | D6 |
| [Bypass · +12V](oomp_normalized/presentation/modules/B21.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) | C3, C4, C1, C2, C5, C6 |
| [Inductor](oomp_normalized/presentation/modules/B22.svg) | [functional_block_power_supply_inductor](../functional_block_power_supply_inductor/README.md) | L1 |
| [Inductor](oomp_normalized/presentation/modules/B23.svg) | [functional_block_power_supply_inductor](../functional_block_power_supply_inductor/README.md) | L2 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 016d5e8088](https://github.com/gloworm-vision/gloworm/tree/016d5e808887e1e0e5b233c69f605bd2b659a5b7) · [Source manifest](../../config/part_details/oomp_project_github_gloworm_vision_gloworm_ledboard_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 14 placements, 0 missing models and 0 placements to review. 16 footprints remain unmatched.

Original design from [gloworm-vision/gloworm](https://github.com/gloworm-vision/gloworm). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.md](../../config/part_details/oomp_project_github_gloworm_vision_gloworm_ledboard_current/original/upstream/1-LICENSE.md) · [2-README.md](../../config/part_details/oomp_project_github_gloworm_vision_gloworm_ledboard_current/original/upstream/2-README.md)

Hardware notice · [CERN-OHL-P-2.0](../../config/part_details/oomp_project_github_gloworm_vision_gloworm_ledboard_current/original/working.kicad_pcb#L18) · CAD title block. Retain Franklin Harding credit.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including AL8860. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

23 blocks · 70 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->

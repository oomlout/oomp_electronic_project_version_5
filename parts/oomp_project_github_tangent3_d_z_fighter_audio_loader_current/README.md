# Audio_Loader

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tangent3_d_z_fighter_audio_loader_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tangent3_d_z_fighter_audio_loader_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 22 eligible references (4.5%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R3 | 1 | [`electronic_resistor_quarter_watt_through_hole_1000_ohm`](https://oom.lt/electronic_resistor_quarter_watt_through_hole_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1uF | Capacitor_THT:C_Disc_D7.5mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C2 | 0.1uF | Capacitor_THT:C_Disc_D7.5mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C3 | 0.1uF | Capacitor_THT:C_Disc_D7.5mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C4 | 330pF | Capacitor_THT:C_Disc_D7.5mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C5 | 0.1uF | Capacitor_THT:C_Disc_D7.5mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C6 | 0.1uF | Capacitor_THT:C_Disc_D7.5mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C7 | 0.1uF | Capacitor_THT:C_Disc_D7.5mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| C8 | 0.1uF | Capacitor_THT:C_Disc_D7.5mm_W2.5mm_P5.00mm | Component family was inferred, but package size was not. |
| D1 | 1N4148 | Diode_THT:D_DO-35_SOD27_P7.62mm_Horizontal | Component family was inferred, but package size was not. |
| D2 | LED | LED_THT:LED_D5.0mm | Component family was inferred, but package size was not. |
| J1 | USB PWR | Connector_USB:USB_Micro-B_Amphenol_10118194_Horizontal | No supported OOMP component family could be inferred. |
| J2 | DE-9 Female | Connector_Dsub:DSUB-9_Female_Horizontal_P2.77x2.84mm_EdgePinOffset4.94mm_Housed_MountingHolesOffset7.48mm | No supported OOMP component family could be inferred. |
| J3 | TS Jack | Connector_Audio:Jack_3.5mm_CUI_SJ1-3533NG_Horizontal | No supported OOMP component family could be inferred. |
| JP1 | Jumper_3_Open | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| Q1 | BC547 | Package_TO_SOT_THT:TO-92_Inline_Wide | Component family was inferred, but package size was not. |
| R1 | 1MΩ | Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal | The exact normalized component is not present in the OOMP parts directory. |
| RN1 | 1KΩ | Resistor_THT:R_Array_SIP5 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN2 | 1KΩ | Resistor_THT:R_Array_SIP4 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| U1 | LM741 | Package_DIP:DIP-8_W7.62mm | No supported OOMP component family could be inferred. |
| U2 | LM393 | Package_DIP:DIP-8_W7.62mm | LM393 value alone cannot override a package incompatible with SOIC-8. |
| U3 | MAX202 | Package_DIP:DIP-16_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tangent3D/Z-FIGHTER)


<!-- square:start -->
## Inside the board

[board_pattern_interface_bus_adapter](../board_pattern_interface_bus_adapter/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [TS jack and LM741](oomp_normalized/presentation/modules/B1.svg) | [functional_block_audio_input](../functional_block_audio_input/README.md) | J3, U1, C1 |
| [LM393 detector](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_comparator](../functional_block_analog_comparator/README.md) | U2, D1, C4, R1, RN1, RN2, C2 |
| [Transistor and indicator](oomp_normalized/presentation/modules/B3.svg) | [functional_block_logic_transistor](../functional_block_logic_transistor/README.md) | Q1, R3, D2 |
| [MAX202 serial interface](oomp_normalized/presentation/modules/B4.svg) | [functional_block_communication_rs232](../functional_block_communication_rs232/README.md) | U3, J2, C3, C5, C6, C7, C8 |
| [Power selection](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_power](../functional_block_connector_power/README.md) | J1, JP1 |

[Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at e037d5c6ee](https://github.com/tangent3D/Z-FIGHTER/tree/e037d5c6ee7a2b4d4341282523836191bc1850df) · [Source manifest](../../config/part_details/oomp_project_github_tangent3_d_z_fighter_audio_loader_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 1 placements, 0 missing models and 0 placements to review. 21 footprints remain unmatched.

Original design from [tangent3D/Z-FIGHTER](https://github.com/tangent3D/Z-FIGHTER). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE.md](../../config/part_details/oomp_project_github_tangent3_d_z_fighter_audio_loader_current/original/upstream/1-LICENSE.md) · [2-readme.md](../../config/part_details/oomp_project_github_tangent3_d_z_fighter_audio_loader_current/original/upstream/2-readme.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The audio loader conditions a jack signal for a serial interface using an amplifier, comparator and MAX202.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 89 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the PIN_9 supply option and jumper position. The setup does not establish supported baud rates. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->

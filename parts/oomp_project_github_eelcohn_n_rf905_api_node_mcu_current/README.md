# hardware/NodeMCU/NodeMCU

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_eelcohn_n_rf905_api_node_mcu_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_eelcohn_n_rf905_api_node_mcu_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 31 eligible references (67.7%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C12 | 3 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C8 | 3 | [`electronic_capacitor_0603_33_pico_farad`](https://oom.lt/electronic_capacitor_0603_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_3_3_nano_farad`](https://oom.lt/electronic_capacitor_0603_3_3_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6 | 1 | [`electronic_capacitor_0603_4_7_nano_farad`](https://oom.lt/electronic_capacitor_0603_4_7_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C9, C10 | 2 | [`electronic_capacitor_0603_5_6_pico_farad`](https://oom.lt/electronic_capacitor_0603_5_6_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13 | 1 | [`electronic_capacitor_0603_4_7_pico_farad`](https://oom.lt/electronic_capacitor_0603_4_7_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, R3, R4 | 3 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C11 | not fitted | Capacitor_SMD:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| IC1 | nRF905 | Package_DFN_QFN:TQFN-32-1EP_5x5mm_P0.5mm_EP2.1x2.1mm | No supported OOMP component family could be inferred. |
| K1L1 | NODEMCU_L | Connector_PinSocket_2.54mm:PinSocket_1x15_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| K1R1 | NODEMCU_R | Connector_PinSocket_2.54mm:PinSocket_1x15_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| K2 | RF out | Connector_Coaxial:SMA_Amphenol_132134_Vertical | No supported OOMP component family could be inferred. |
| L1 | 12nH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 10nH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| L3 | 12nH | Inductor_SMD:L_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| T1 | BC547 | Package_TO_SOT_SMD:SOT-323_SC-70 | Component family was inferred, but package size was not. |
| X1 | 16MHz | Crystal:Crystal_HC49-4H_Vertical | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/eelcohn/nRF905-API)

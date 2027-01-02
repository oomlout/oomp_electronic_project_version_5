# STM32F767ZI_LCC_PNET_Router/STM32F767ZI_LCC_PNET_Router

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_robert_pheller_rpi_rrcircuits_stm32_f767_zi_lcc_pnet_router_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_robert_pheller_rpi_rrcircuits_stm32_f767_zi_lcc_pnet_router_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 42 eligible references (26.2%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 52 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C201, C301, C402 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C202, C302 | 2 | [`electronic_capacitor_0603_47_nano_farad`](https://oom.lt/electronic_capacitor_0603_47_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C403, C404 | 2 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D201, D202, D301, D302 | 4 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C203 | 15 uf 15V | Capacitor_SMD:CP_Elec_4x5.8 | Component family was inferred, but package size was not. |
| C303 | 15 uf 15V | Capacitor_SMD:CP_Elec_4x5.8 | Component family was inferred, but package size was not. |
| C401 | 10uf | Capacitor_SMD:CP_Elec_5x5.3 | Component family was inferred, but package size was not. |
| CN7 | ST_MORPHO | STMorpho:ST_Morpho | Component family was inferred, but package size was not. |
| CN10 | ST_MORPHO | STMorpho:ST_Morpho | Component family was inferred, but package size was not. |
| D203 | SB240 | Diode_SMD:D_PowerDI-123 | Component family was inferred, but package size was not. |
| D204 | SB240 | Diode_SMD:D_PowerDI-123 | Component family was inferred, but package size was not. |
| J201 | Termination | Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J202 | RJ45 | RJ45:RJ45_8N-S | No supported OOMP component family could be inferred. |
| J203 | RJ45 | RJ45:RJ45_8N-S | No supported OOMP component family could be inferred. |
| J301 | Termination | Connector_PinHeader_2.54mm:PinHeader_2x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J302 | PNET | RJ12Molex:95501-2661 | No supported OOMP component family could be inferred. |
| J303 | PNET | RJ12Molex:95501-2661 | No supported OOMP component family could be inferred. |
| L401 | 4.7uH | Inductor_SMD:L_7.3x7.3_H4.5 | Component family was inferred, but package size was not. |
| MH | MountingHole_2-5mm_RevA_Date21Jun2010 | MountingHole_2-5mm_RevA_Date21Jun2010 | Component family was inferred, but package size was not. |
| R201 | 160 Ohms | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R202 | 160 Ohms | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R203 | 60 Ohms | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R204 | 60 Ohms | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R301 | 160 Ohms | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R302 | 160 Ohms | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R303 | 60 Ohms | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R304 | 60 Ohms | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| T201 | + LCC Power Out | TerminalBlock_TE-Connectivity:TerminalBlock_TE_282834-2_1x02_P2.54mm_Horizontal | No supported OOMP component family could be inferred. |
| T202 | + LCC Power In | TerminalBlock_TE-Connectivity:TerminalBlock_TE_282834-2_1x02_P2.54mm_Horizontal | No supported OOMP component family could be inferred. |
| T401 | + PNet Power In | TerminalBlock_TE-Connectivity:TerminalBlock_TE_282834-2_1x02_P2.54mm_Horizontal | No supported OOMP component family could be inferred. |
| U201 | LM358 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U202 | TCAN332DR | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U301 | LM358 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U302 | TCAN332DR | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U401 | AP63205 | Package_TO_SOT_SMD:TSOT-23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/RobertPHeller/RPi-RRCircuits)

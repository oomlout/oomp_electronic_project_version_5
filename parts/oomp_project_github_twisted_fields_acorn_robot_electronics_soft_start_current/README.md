# soft_start/soft_start

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_twisted_fields_acorn_robot_electronics_soft_start_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_twisted_fields_acorn_robot_electronics_soft_start_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 59 eligible references (42.4%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 51 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_20_pico_farad`](https://oom.lt/electronic_capacitor_0603_20_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C14, C15, C29, C30, C31, C33, C34, C35, C36, C37 | 11 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16, C32 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D28, D29 | 2 | [`electronic_diode_switching_sod_323_onsemi_1n4148ws`](https://oom.lt/electronic_diode_switching_sod_323_onsemi_1n4148ws) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_1100_ohm`](https://oom.lt/electronic_resistor_0603_1100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R36, R39 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4 | 1 | [`electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040`](https://oom.lt/electronic_ic_microcontroller_dual_core_arm_cortex_m0_plus_qfn_56_7_mm_x_7_mm_raspberry_pi_rp2040) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Y1 | 1 | [`electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf`](https://oom.lt/electronic_crystal_3225_surface_mount_4_pin_12_mhz_20_pf) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 4.7uF 100V | Capacitor_SMD:C_1210_3225Metric | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 47uF 63V solid | Capacitor_SMD:CP_Elec_8x10.5 | Component family was inferred, but package size was not. |
| C7 | 4.7uF 100V | Capacitor_SMD:C_1210_3225Metric | The exact normalized component is not present in the OOMP parts directory. |
| D1 | SS310 | Diode_SMD:D_SMA | Component family was inferred, but package size was not. |
| D2 | Zener 10v | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| D33 | Zener 10v | Diode_SMD:D_SOD-323 | Component family was inferred, but package size was not. |
| H1 | MountingHole | supercap:MountingHole_3.9mm_Plastite_#6 | Component family was inferred, but package size was not. |
| H2 | MountingHole | supercap:MountingHole_3.9mm_Plastite_#6 | Component family was inferred, but package size was not. |
| H3 | MountingHole | supercap:MountingHole_3.9mm_Plastite_#6 | Component family was inferred, but package size was not. |
| H4 | MountingHole | supercap:MountingHole_3.9mm_Plastite_#6 | Component family was inferred, but package size was not. |
| J2 | Conn_01x06 | parts:Ckmtw-W-2510S06P_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Power Output | Connector_Anderson:PowerPole_PP45_1336G1_1x2_Horizontal | Component family was inferred, but package size was not. |
| J4 | Conn_01x02 | Connector_Anderson:PowerPole_PP45_1336G1_1x2_Horizontal | Component family was inferred, but package size was not. |
| J5 | Conn_01x02 | Connector_Anderson:PowerPole_PP45_1336G1_1x2_Horizontal | Component family was inferred, but package size was not. |
| L3 | 47uH | Inductor_SMD:L_Chilisin_BMRB00060612 | Component family was inferred, but package size was not. |
| Q1 | Q_NMOS_GSD | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | Q_NMOS_GSD | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | 100V 34A PMOS | Package_TO_SOT_SMD:TO-252-2 | Component family was inferred, but package size was not. |
| Q4 | 100V 34A PMOS | Package_TO_SOT_SMD:TO-252-2 | Component family was inferred, but package size was not. |
| Q5 | 100V 34A PMOS | Package_TO_SOT_SMD:TO-252-2 | Component family was inferred, but package size was not. |
| Q6 | 100V 34A PMOS | Package_TO_SOT_SMD:TO-252-2 | Component family was inferred, but package size was not. |
| R3 | 2k 2 watt | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R13 | 3mΩ | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 3mΩ | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R34 | 50k 0.1% | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R35 | 50k 0.1% | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R37 | 50k 0.1% | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R38 | 50k 0.1% | Resistor_SMD:R_0603_1608Metric | The exact normalized component is not present in the OOMP parts directory. |
| R40 | 2k 2 watt | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| TP1 | TestPoint | TestPoint:TestPoint_Loop_D2.60mm_Drill1.6mm_Beaded | No supported OOMP component family could be inferred. |
| U1 | USBLC6-4SC6 | Package_TO_SOT_SMD:SOT-23-6 | No supported OOMP component family could be inferred. |
| U2 | W25Q128JVSIQ | Package_SO:SOIC-8_5.23x5.23mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | LD1117S33TR_SOT223 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U7 | INA181A2 | Package_TO_SOT_SMD:SOT-23-6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Twisted-Fields/acorn-robot-electronics)

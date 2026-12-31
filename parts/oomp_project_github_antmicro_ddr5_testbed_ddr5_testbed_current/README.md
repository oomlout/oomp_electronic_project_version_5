# ddr5-testbed

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_ddr5_testbed_ddr5_testbed_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_ddr5_testbed_ddr5_testbed_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **14 of 62 eligible references (22.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C34 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C38, C39 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D3, D4 | 4 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R13, R14 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R9, R10, R11, R12 | 4 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C2 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C3 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C4 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C5 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C6 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C7 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C8 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C9 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C10 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C11 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C12 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C13 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C14 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C15 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C18 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C23 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C24 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C25 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C26 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C28 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C30 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C32 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C37 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| FB1 | FB_220Z_1.5A_WE-CBF_0805 | antmicro-footprints:FB_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| FB2 | FB_220Z_1.5A_WE-CBF_0805 | antmicro-footprints:FB_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| FB3 | FB_220Z_1.5A_WE-CBF_0805 | antmicro-footprints:FB_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| IC1 | PCA6408A_TSSOP | antmicro-footprints:TSSOP-16_4.4x5mm_P0.65mm | No supported OOMP component family could be inferred. |
| IC2 | AT24CS01_SOT23 | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |
| J1 | PCB-Edge_SODIMM_2x130_DDR4 | antmicro-footprints:PCB-Edge_SODIMM_2x130_DDR4 | No supported OOMP component family could be inferred. |
| kibuzzard-623AE55E | G*** | label | No supported OOMP component family could be inferred. |
| L1 | L_2.2u_1.5A_0806 | antmicro-footprints:L_0806_2016Metric | No supported OOMP component family could be inferred. |
| R1 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R2 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R4 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R5 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_240R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R7 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R15 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R16 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R17 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R19 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| TP1 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP2 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP3 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| U1 | MT60B2G8HB-48B_A | antmicro-footprints:BGA-82_11x9mm_Layout13x11_P0.8mm_DDR5_MO-210-AN | No supported OOMP component family could be inferred. |
| U2 | TPS613221A_SOT-23-5 | antmicro-footprints:SOT-23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/ddr5-testbed)

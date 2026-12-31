# oculink-to-10gbe-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_oculink_10gbe_adapter_oculink_to_10gbe_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_oculink_10gbe_adapter_oculink_to_10gbe_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **47 of 429 eligible references (11.0%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 463 other references. The PCB contains 512 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C37, C51, C70, C74, C75, C76, C77, C128, C130, C138, C162, C171, C179, C185, C188 | 15 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C48, C49, C50, C60, C61, C62 | 6 | [`electronic_capacitor_0402_470_pico_farad`](https://oom.lt/electronic_capacitor_0402_470_pico_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D2, D3, D11, D15, D16, D17, D18, D19, D20 | 9 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| FB1, FB3, FB4, FB5, FB6, FB7 | 6 | [`electronic_ferrite_bead_0603_600_ohm_500_milliamp`](https://oom.lt/electronic_ferrite_bead_0603_600_ohm_500_milliamp) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R27 | 1 | [`electronic_resistor_0402_300_ohm`](https://oom.lt/electronic_resistor_0402_300_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R49, R50 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R127, R144, R145, R146, R147, R148, R170 | 7 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C2 | C_33p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C3 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C4 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C5 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C6 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C7 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C8 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C9 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C10 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C12 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C13 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C14 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C15 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C16 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C17 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C18 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C19 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C21 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C22 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C23 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C24 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C25 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C26 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C27 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C28 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C30 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C31 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C32 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C33 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C34 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C35 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C36 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C38 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C40 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C41 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C42 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C43 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C44 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C45 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C46 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C47 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C52 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C53 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C54 | C_220u_1206_6V3 | antmicro-footprints:C_1206_3216Metric | The component value could not be normalized into an OOMP ID. |
| C55 | C_100u_0805 | antmicro-footprints:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C56 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C57 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C58 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C59 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C63 | C_100u_0805 | antmicro-footprints:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C64 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C65 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C66 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C67 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C68 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C69 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C71 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C72 | C_5p6_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C73 | C_5p6_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C78 | C_Pol_470u_6.3V_Vishay-TR3-D | antmicro-footprints:C_Pol_EIA-D | Component family was inferred, but package size was not. |
| C79 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C80 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C81 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C82 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C83 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C84 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C85 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C86 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C87 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C88 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C89 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C90 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C91 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C92 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C93 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C94 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C95 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C96 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C97 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C98 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C99 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C100 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C101 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C102 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C103 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C104 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C105 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C106 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C107 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C108 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C109 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C110 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C111 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C112 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C113 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C114 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C115 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C116 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C117 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C118 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C119 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C120 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C121 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C122 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C123 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C124 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C125 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C126 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C127 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C129 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C131 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C132 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C133 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C134 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C135 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C136 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C137 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C139 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C140 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C141 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C142 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C143 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C144 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C145 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C146 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C147 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C148 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C149 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C150 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C151 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C152 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C153 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C154 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C155 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C156 | C_Pol_470u_6.3V_Vishay-TR3-D | antmicro-footprints:C_Pol_EIA-D | Component family was inferred, but package size was not. |
| C157 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C158 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C159 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C160 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C161 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C163 | C_100u_0805 | antmicro-footprints:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C164 | C_100u_0805 | antmicro-footprints:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C165 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C166 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C167 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C168 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C169 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C170 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C172 | C_100u_0805 | antmicro-footprints:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C173 | C_100u_0805 | antmicro-footprints:C_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| C174 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C175 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C176 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C177 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C178 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C180 | C_47u_0603 | antmicro-footprints:C_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| C181 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C182 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C183 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C184 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C186 | C_10u_10V_X7R_0603 | antmicro-footprints:C_0603_1608Metric | Check the additional ratings 10V, X7R. |
| C187 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C189 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C190 | C_220n_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C191 | C_220n_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C192 | C_220n_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C193 | C_220n_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C194 | C_220n_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C195 | C_220n_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C196 | C_220n_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C197 | C_220n_16V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 16V. |
| C198 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C200 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C201 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C202 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C203 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C204 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C205 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C206 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C207 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C208 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C211 | C_1u_25V_0402 | antmicro-footprints:C_0402_1005Metric | Check the additional ratings 25V. |
| C215 | C_10p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C216 | C_10p_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| D1 | SZSMF4L14AT3G | antmicro-footprints:SOD-123FL | Component family was inferred, but package size was not. |
| D4 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D5 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D6 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D7 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D8 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D9 | ESD204DQAR | antmicro-footprints:USON-10_2.5x1mm_P0.5mm | Component family was inferred, but package size was not. |
| D10 | PESD5Z5_0F | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D12 | RB521S30T1G | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| FB2 | FB_330Z_1.5A_Murata-BLM21PG_0805 | antmicro-footprints:FB_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | Molex_Nano-Fit_1x2_SMD_1054301202 | antmicro-footprints:Conn_Molex_Nano-Fit_1x2_SMD_1054301202 | Component family was inferred, but package size was not. |
| J2 | USB-C_GCT_USB4105-GF-A | antmicro-footprints:USB-C_Receptacle_GCT_USB4105-GF-A | Component family was inferred, but package size was not. |
| J3 | Bus_RJ45_JTH-0024NL | antmicro-footprints:RJ45_JTH-0024NL | No supported OOMP component family could be inferred. |
| J4 | MP_Terminal_M3_THT_7760 | antmicro-footprints:MP_Terminal_M3_THT_7760 | No supported OOMP component family could be inferred. |
| J5 | MP_Terminal_M3_THT_7760 | antmicro-footprints:MP_Terminal_M3_THT_7760 | No supported OOMP component family could be inferred. |
| J6 | Bus_RJ45_JTH-0024NL | antmicro-footprints:RJ45_JTH-0024NL | No supported OOMP component family could be inferred. |
| J9 | OCuLink_x4_Amphenol_G14A421211112HR_CUSTOM_device_side | antmicro-footprints:Amphenol_G14A421211112HR | No supported OOMP component family could be inferred. |
| L1 | L_2u2_5.8A_WE-PMFI-35329222 | antmicro-footprints:L_WE-PMFI-353220 | No supported OOMP component family could be inferred. |
| L2 | L_1u_10A_Bourns-SRP4021HMT | antmicro-footprints:L_Bourns-SRP4021HMT | No supported OOMP component family could be inferred. |
| L3 | L_1u_10A_Bourns-SRP4021HMT | antmicro-footprints:L_Bourns-SRP4021HMT | No supported OOMP component family could be inferred. |
| L4 | L_1u_10A_Bourns-SRP4021HMT | antmicro-footprints:L_Bourns-SRP4021HMT | No supported OOMP component family could be inferred. |
| L5 | L_1u_10A_Bourns-SRP4021HMT | antmicro-footprints:L_Bourns-SRP4021HMT | No supported OOMP component family could be inferred. |
| L6 | L_2n4_0.85A_0402 | antmicro-footprints:L_0402_1005Metric | No supported OOMP component family could be inferred. |
| L7 | L_2n4_0.85A_0402 | antmicro-footprints:L_0402_1005Metric | No supported OOMP component family could be inferred. |
| L8 | L_1u_10A_Bourns-SRP4021HMT | antmicro-footprints:L_Bourns-SRP4021HMT | No supported OOMP component family could be inferred. |
| L9 | L_4u7_1.55A_Bourns-SRP2512A | antmicro-footprints:L_Bourns-SRP2512A | No supported OOMP component family could be inferred. |
| L11 | L_4u7_1.55A_Bourns-SRP2512A | antmicro-footprints:L_Bourns-SRP2512A | No supported OOMP component family could be inferred. |
| MP1 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP2 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP3 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP4 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP5 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP6 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP7 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| MP8 | MP_Pad6mm_Drill3.2mm | antmicro-footprints:MP_Pad6mm_Drill3.2mm | No supported OOMP component family could be inferred. |
| Q1 | 2N7002_SOT-23-3 | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| Q2 | SQS401EN-T1_BE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| Q3 | SQS401EN-T1_BE3 | antmicro-footprints:Vishay_PowerPAK_1212-8_Single | Component family was inferred, but package size was not. |
| Q4 | 2N7002_SOT-23-3 | antmicro-footprints:SOT-23-3 | Component family was inferred, but package size was not. |
| Q5 | DTC014T_SOT-416 | antmicro-footprints:SOT-416 | Component family was inferred, but package size was not. |
| Q7 | DTC014T_SOT-416 | antmicro-footprints:SOT-416 | Component family was inferred, but package size was not. |
| Q8 | DTC014T_SOT-416 | antmicro-footprints:SOT-416 | Component family was inferred, but package size was not. |
| Q9 | DTC014T_SOT-416 | antmicro-footprints:SOT-416 | Component family was inferred, but package size was not. |
| R1 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R2 | R_255k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R3 | R_90k9_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R4 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R6 | R_20k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R7 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R8 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R9 | R_16k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R10 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R11 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R12 | R_30k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R13 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R14 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R15 | R_63k4_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R16 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R17 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_30k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R19 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R20 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_20k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R22 | R_5k1_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R23 | R_5k1_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R24 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R25 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R26 | R_30k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R28 | R_0R_22.4A_0603 | antmicro-footprints:R_0603_1608Metric | Check the additional ratings 22.4A. |
| R29 | R_20k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R30 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R31 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R32 | R_30k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R33 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R34 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R35 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R36 | R_220R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R37 | R_220R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R38 | R_220R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R39 | R_220R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R40 | R_220R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R41 | R_220R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R42 | R_22R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R43 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R44 | R_22R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R45 | R_150R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R46 | R_150R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R47 | R_10R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R48 | R_10R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R51 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R52 | R_8k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R53 | R_8k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R54 | R_8k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R55 | R_8k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R56 | R_4k75_0.5%_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R57 | R_4k53_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R58 | R_6k04_0.1%_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R59 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R60 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R61 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R62 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R63 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R64 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R65 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R66 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R67 | R_10R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R68 | R_10R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R69 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R70 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R71 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R74 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R75 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R76 | R_8k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R78 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R79 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R80 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R81 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R83 | R_22R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R84 | R_22R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R85 | R_22R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R86 | R_22R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R87 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R88 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R89 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R90 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R91 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R92 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R93 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R94 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R95 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R98 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R99 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R100 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R101 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R102 | R_22R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R103 | R_3k3_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R104 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R105 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R106 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R110 | R_8k2_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R111 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R112 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R113 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R114 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R115 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R116 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R117 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R119 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R121 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R128 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R129 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R130 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R131 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R132 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R133 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R134 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R135 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R136 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R137 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R138 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R139 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R140 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R141 | R_100R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R142 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R143 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R149 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R162 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R163 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R167 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R168 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R169 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R171 | R_2k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R173 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| SW1 | SW_DS04-254-1-01BK-SMT | antmicro-footprints:SW_DS04-254-1-01BK-SMT | No supported OOMP component family could be inferred. |
| TP27 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP28 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP29 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP30 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP31 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP32 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP33 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP34 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| TP35 | TP_1mm_SMD | antmicro-footprints:TP_SMD_1mm | No supported OOMP component family could be inferred. |
| U1 | TPS566231P | antmicro-footprints:VQFN-HR-9_2x1.5mm | No supported OOMP component family could be inferred. |
| U2 | TPS566231P | antmicro-footprints:VQFN-HR-9_2x1.5mm | No supported OOMP component family could be inferred. |
| U3 | TPS566231P | antmicro-footprints:VQFN-HR-9_2x1.5mm | No supported OOMP component family could be inferred. |
| U4 | TPS566231P | antmicro-footprints:VQFN-HR-9_2x1.5mm | No supported OOMP component family could be inferred. |
| U5 | TPS566231P | antmicro-footprints:VQFN-HR-9_2x1.5mm | No supported OOMP component family could be inferred. |
| U7 | NTS0102_TSSOP | antmicro-footprints:TSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U8 | NTS0102_TSSOP | antmicro-footprints:TSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U9 | EZX710AT2_S_LMR5 | antmicro-footprints:FCBGA-503_22x22mm_Layout21x24_P1mm | No supported OOMP component family could be inferred. |
| U10 | 74LVC1G07_SOT-753 | antmicro-footprints:SOT-753 | No supported OOMP component family could be inferred. |
| U11 | LTC4412IS6 | antmicro-footprints:SOT-23-6 | No supported OOMP component family could be inferred. |
| U12 | LTC4412IS6 | antmicro-footprints:SOT-23-6 | No supported OOMP component family could be inferred. |
| U13 | AT25DF641A-SH | antmicro-footprints:SOIC-8_5.3x5.3x2mm_P1.27mm | No supported OOMP component family could be inferred. |
| Y1 | Oscillator_25MHz_511ABA25M0000BAGR | antmicro-footprints:Oscillator_SMD_Skyworks_SI511_5x3.2x1.17mm | No supported OOMP component family could be inferred. |
| Y2 | Resonator_50MHz_XRCGE | antmicro-footprints:Resonator_SMD_Murata_XRCGB_2x1.6x0.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/oculink-10gbe-adapter)

# bmc-reference-osm

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_osm_l_bmc_som_bmc_reference_osm_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_antmicro_osm_l_bmc_som_bmc_reference_osm_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **72 of 360 eligible references (20.0%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 390 other references. The PCB contains 388 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C7, C8, C9, C10, C13, C15, C16, C18, C19, C21, C22, C23, C24, C69, C80, C98, C124, C127, C129, C133, C210 | 21 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C11, C12, C14, C17, C20, C25, C26, C27, C28, C29, C30, C31, C32, C33, C34, C35, C36, C118, C120, C139 | 20 | [`electronic_capacitor_0402_10_micro_farad`](https://oom.lt/electronic_capacitor_0402_10_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C65, C70, C71, C77, C78, C205 | 6 | [`electronic_capacitor_0402_1_micro_farad`](https://oom.lt/electronic_capacitor_0402_1_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C72, C73, C74, C75, C76, C106 | 6 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| C82, C97, C122 | 3 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| D1, D2, D4, D9, D10 | 5 | [`electronic_led_0402`](https://oom.lt/electronic_led_0402) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R17, R42, R44 | 4 | [`electronic_resistor_0402_220_ohm`](https://oom.lt/electronic_resistor_0402_220_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R46, R86 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R52 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R85 | 1 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |
| R91, R103, R114 | 3 | [`electronic_resistor_0402_100000_ohm`](https://oom.lt/electronic_resistor_0402_100000_ohm) | Manufacturer library label, package code, two SMD pads and nominal value agree. Retain the original MPN for purchasing. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C2 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C3 | C_100n_0201_25V | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C4 | C_100n_0201_25V | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C5 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C6 | C_100n_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C37 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C38 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C39 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C40 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C41 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C42 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C43 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C44 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C45 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C46 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C47 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C48 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C49 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C50 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C51 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C52 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C53 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C54 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C55 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C56 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C57 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C58 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C59 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C60 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C61 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C62 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C63 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C64 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C66 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C67 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C68 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C79 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C81 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C83 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C84 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C85 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C86 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C87 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C88 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C89 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C90 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C91 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C92 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C93 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C94 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C95 | C_4u7_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C96 | C_1u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C99 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C100 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C101 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C102 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C103 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C104 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C105 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C107 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C108 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C109 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C110 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C111 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C112 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C113 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C114 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C115 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C116 | C_22u_16V_0603 | antmicro-footprints:C_0603_1608Metric_EIA | The component value could not be normalized into an OOMP ID. |
| C117 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C119 | C_10u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C121 | C_10u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C123 | C_2u2_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C125 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C126 | C_10u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C128 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C130 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C131 | C_10u_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C132 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C134 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C135 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C136 | C_100n_0402 | antmicro-footprints:C_0402_1005Metric | Review the reported pin or net disagreement. |
| C140 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C141 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C142 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C143 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C144 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C145 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C146 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C147 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C148 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C149 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C150 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C151 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C152 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C153 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C154 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C155 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C156 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C157 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C158 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C159 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C160 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C161 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C162 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C163 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C164 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C165 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C166 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C167 | C_22u_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C168 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C169 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C170 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C171 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C172 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C173 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C174 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C175 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C176 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C177 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C178 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C179 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C180 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C181 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C182 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C183 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C184 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C185 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C186 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C187 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C188 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C189 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C190 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C191 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C192 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C193 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C194 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C195 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C196 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C197 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C198 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C199 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C200 | C_1u_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C201 | C_22p_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C202 | C_22p_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C203 | C_12p_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C204 | C_12p_0201 | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C206 | C_100n_0201_25V | antmicro-footprints:C_0201 | The component value could not be normalized into an OOMP ID. |
| C207 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C208 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| C209 | C_22u_10V_0402 | antmicro-footprints:C_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| D3 | BAT54-02V-G3-08 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D5 | BAT54-02V-G3-08 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D7 | BAT54-02V-G3-08 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| D8 | BAT54-02V-G3-08 | antmicro-footprints:SOD-523 | Component family was inferred, but package size was not. |
| FB1 | FB_120Z_2A_Murata-BLM15PX121SN1D_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| FB2 | FB_120Z_2A_Murata-BLM15PX121SN1D_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| FB3 | FB_120Z_2A_Murata-BLM15PX121SN1D_0402 | antmicro-footprints:FB_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| L1 | L_470n_4.5A_0805 | antmicro-footprints:L_0806_2016Metric | No supported OOMP component family could be inferred. |
| L2 | L_470n_4.5A_0805 | antmicro-footprints:L_0806_2016Metric | No supported OOMP component family could be inferred. |
| L3 | L_470n_4.5A_0805 | antmicro-footprints:L_0806_2016Metric | No supported OOMP component family could be inferred. |
| L4 | L_470n_4.5A_0805 | antmicro-footprints:L_0806_2016Metric | No supported OOMP component family could be inferred. |
| L5 | L_470n_4.5A_0805 | antmicro-footprints:L_0806_2016Metric | No supported OOMP component family could be inferred. |
| L6 | L_100n_16A_WE-PMFI-353220 | antmicro-footprints:L_WE-PMFI-353220 | No supported OOMP component family could be inferred. |
| Q1 | DTC014T_SOT-416 | antmicro-footprints:SOT-416 | Component family was inferred, but package size was not. |
| Q2 | PJE138K | antmicro-footprints:SOT-523 | Component family was inferred, but package size was not. |
| Q3 | DTC014T_SOT-416 | antmicro-footprints:SOT-416 | Component family was inferred, but package size was not. |
| Q4 | DTC014T_SOT-416 | antmicro-footprints:SOT-416 | Component family was inferred, but package size was not. |
| Q5 | DTC014T_SOT-416 | antmicro-footprints:SOT-416 | Component family was inferred, but package size was not. |
| R1 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R2 | R_200R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R3 | R_5R1_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R4 | R_5R1_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R5 | R_50R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R6 | R_49R9_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R7 | R_50R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R8 | R_49R9_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R9 | R_50R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R10 | R_50R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R11 | R_4x2k2_0201_array | antmicro-footprints:R_Array_4x0201_Panasonic_EXB18V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R13 | R_200R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R15 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R16 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R18 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R19 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R21 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R22 | R_1k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R23 | R_1k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R25 | R_200R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R27 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R28 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R29 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R30 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R31 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R32 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R33 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R35 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R36 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R37 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R39 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R40 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R41 | R_4k7_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R43 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R47 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R48 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R49 | R_4x2k2_0201_array | antmicro-footprints:R_Array_4x0201_Panasonic_EXB18V | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| R50 | R_240R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R51 | R_240R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R53 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R54 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R55 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R56 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R57 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R58 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R59 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R61 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R62 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R63 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R64 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R65 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R66 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R67 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R68 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R69 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R70 | R_10k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R71 | R_0R01_330mW_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R72 | R_0R01_330mW_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R73 | R_0R01_330mW_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R74 | R_0R01_330mW_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R75 | R_0R01_330mW_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R76 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R78 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R79 | R_5k1_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R80 | R_5k1_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R81 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R82 | R_1k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R83 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R84 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R87 | R_200k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R88 | R_300k_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R89 | R_0R01_330mW_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R93 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R94 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R95 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R96 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R97 | R_120R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R98 | R_0R01_330mW_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R99 | R_0R01_330mW_0402 | antmicro-footprints:R_0402_1005Metric | The component value could not be normalized into an OOMP ID. |
| R100 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R101 | R_100k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R102 | R_100k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R104 | R_0R_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| R105 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R106 | R_100k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R107 | R_100k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R108 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R109 | R_0R_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R110 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R111 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R112 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R113 | R_10k_0201 | antmicro-footprints:R_0201 | The component value could not be normalized into an OOMP ID. |
| R116 | R_100k_0402 | antmicro-footprints:R_0402_1005Metric | Review the reported pin or net disagreement. |
| U1 | LFCPNX-100-8CBG256C | antmicro-footprints:FCCSP-256_14x14mm_Layout16x16_P0.8mm | No supported OOMP component family could be inferred. |
| U2 | MIMX94398DVMMAA | antmicro-footprints:BGA-841-548_15x15mm_Layout29x29_P0.5mm | No supported OOMP component family could be inferred. |
| U3 | TMP1075NDRLR | antmicro-footprints:SOT-563 | No supported OOMP component family could be inferred. |
| U4 | SY75602BTWL-TR | antmicro-footprints:VDFN-8_1.6x1.4mm_P0.4mm | No supported OOMP component family could be inferred. |
| U5 | W25Q64JVZEIQ | antmicro-footprints:WSON-8_6x8x0.5mm_P1.27mm | No supported OOMP component family could be inferred. |
| U6 | HD3SS3202IRSVR | antmicro-footprints:UQFN-16-1.8x2.6mm_P0.4mm_Texas_RSV0016A | No supported OOMP component family could be inferred. |
| U7 | MT53E2G32D4DE-046_AUT | antmicro-footprints:BGA-264-200_10x14.5mm_Layout12x22_P0.8x0.65mm | No supported OOMP component family could be inferred. |
| U8 | MT25QU01GBBB8_T-PBGA-24 | antmicro-footprints:BGA-25-24_6x8mm_Layout5x5_P1x1mm | No supported OOMP component family could be inferred. |
| U9 | MT25QU01GBBB8_T-PBGA-24 | antmicro-footprints:BGA-25-24_6x8mm_Layout5x5_P1x1mm | No supported OOMP component family could be inferred. |
| U10 | MT25QU01GBBB8_T-PBGA-24 | antmicro-footprints:BGA-25-24_6x8mm_Layout5x5_P1x1mm | No supported OOMP component family could be inferred. |
| U11 | MT25QU01GBBB8_T-PBGA-24 | antmicro-footprints:BGA-25-24_6x8mm_Layout5x5_P1x1mm | No supported OOMP component family could be inferred. |
| U12 | 74LVC1G08GM | antmicro-footprints:XSON-6_1x1.45mm_P0.5mm | No supported OOMP component family could be inferred. |
| U13 | PPF9455AVSA4ES | antmicro-footprints:QFN-56-1EP_8x8mm_P0.5mm | No supported OOMP component family could be inferred. |
| U14 | 74AUP1G125GM-Q100X | antmicro-footprints:XSON-6_1x1.45mm_P0.5mm | No supported OOMP component family could be inferred. |
| U15 | 74AUP1G125GM-Q100X | antmicro-footprints:XSON-6_1x1.45mm_P0.5mm | No supported OOMP component family could be inferred. |
| U16 | MPF5302AMDA0ES | antmicro-footprints:HW-QFN-24_3.5x4.5mm_P0.5mm_NXP_SOT2090-1_SC | No supported OOMP component family could be inferred. |
| U17 | MPM3834CGPA-Z | antmicro-footprints:ECLGA-14-2.5x2.5x1.2mm_P0.5mm | No supported OOMP component family could be inferred. |
| U19 | OSM-L_Module-side | antmicro-footprints:OSM-L_Module-side | No supported OOMP component family could be inferred. |
| U20 | MT35XU512ABA1G12-0AAT | antmicro-footprints:FBGA-25-24_6x8mm_Layout5x5_P1mm | No supported OOMP component family could be inferred. |
| U21 | 74LVC1G08GM | antmicro-footprints:XSON-6_1x1.45mm_P0.5mm | No supported OOMP component family could be inferred. |
| U22 | SY75602BTWL-TR | antmicro-footprints:VDFN-8_1.6x1.4mm_P0.4mm | No supported OOMP component family could be inferred. |
| Y1 | Oscillator_156.25MHz_AK2LPHEF1 | antmicro-footprints:Oscillator_SMD_Abracon_AK2LPHEF1_2.5x2x1mm | No supported OOMP component family could be inferred. |
| Y2 | Oscillator_100MHz_AMJMEFB | antmicro-footprints:Oscillator_SMD_KYOCERA-AVX_KC2016Z_2x1.6mm | No supported OOMP component family could be inferred. |
| Y3 | Resonator_32.768kHz_ECX-1210 | antmicro-footprints:Resonator_SMD_ECS_ECX-1210_1.2x1x0.5mm | No supported OOMP component family could be inferred. |
| Y4 | Resonator_24MHz_ECX-1247 | antmicro-footprints:Resonator_SMD_ECS_ECX-1247_1.6x1.2x0.3mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/antmicro/osm-l-bmc-som)

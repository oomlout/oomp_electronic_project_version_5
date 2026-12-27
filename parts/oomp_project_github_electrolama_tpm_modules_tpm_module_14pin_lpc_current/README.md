# tpm-module-14pin-lpc/Revision A1/tpm-module-14pin-lpc-RevA1

[Board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/board_explorer.html) · [Interactive BOM](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/data/interactivehtmlbom/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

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

| KiCad populated view | Isometric view |
| :---: | :---: |
| [![KiCad populated view](oomp_normalized/presentation/previews/pcb_3d_populated.webp)](oomp_normalized/presentation/images/pcb_3d_populated.png) | [![Isometric view](oomp_normalized/presentation/previews/pcb_isometric.webp)](oomp_normalized/presentation/images/pcb_isometric.png) |

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **10 of 10 eligible references (100.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 12 other references. The PCB contains 10 footprints. The last render placed 9 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3, C4, C5, C6 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665`](https://oom.lt/electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_14_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_14_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **49 DRC violations** (1 errors and 48 warnings) and **0 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/electrolama/tpm-modules)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_tpm_modules_tpm_module_14pin_lpc_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [security](../../navigation/board_pattern/security/README.md) / [lpc](../../navigation/board_pattern/security/lpc/README.md) / [electrolama](../../navigation/board_pattern/security/lpc/electrolama/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="TPM Module 14 Pin LPC modules">](oomp_normalized/presentation/module_square.svg)

[Security](#security-blocks) | [Connector](#connector-blocks)

### Security blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · LPC TPM](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [trusted_platform_module](../../navigation/functional_block/security/trusted_platform_module/README.md) / [lpc](../../navigation/functional_block/security/trusted_platform_module/lpc/README.md) / [slb9665](../../navigation/functional_block/security/trusted_platform_module/lpc/slb9665/README.md) / [electrolama](../../navigation/functional_block/security/trusted_platform_module/lpc/slb9665/electrolama/README.md) / [elec_79e3a5](../../navigation/functional_block/security/trusted_platform_module/lpc/slb9665/electrolama/elec_79e3a5/README.md) | [IC1 Infineon-SLB9665](https://oom.lt/electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9665) · [C1 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C4 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C5 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C6 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · LPC host](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e3a5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [electrolama](../../navigation/functional_block/connector/header/electrolama/README.md) / [elec_79e3a5](../../navigation/functional_block/connector/header/electrolama/elec_79e3a5/README.md) | [J1 Conn_02x07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_14_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Native LPC design. Four multiplexed LAD lines distinguish it from SPI TPMs. FRAME and RESET have independent 10k pull-ups.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

2 blocks · 48 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B2) | LPC host | LAD0 to LAD3, LPC_CLK, LPC_FRAME, LPC_RESET and SERIRQ reach IC1. The host supplies VDD. |
<!-- catalogue-blocks:end -->

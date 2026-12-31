# tpm-module-12pin-spi/Revision A1/tpm-module-12pin-spi-RevA1

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [Front](oomp_normalized/presentation/images/pcb_front.png) · [Back](oomp_normalized/presentation/images/pcb_back.png) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 8 eligible references (100.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 8 footprints. The last render placed 7 component models. Check model coverage for IC1.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0402_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C2, C3 | 2 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| IC1 | 1 | [`electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670`](https://oom.lt/electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670) | Exact OOMP ID resolved from the recorded component identity and package evidence. | missing_model |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2, R3 | 3 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

Every eligible reference has an accepted OOMP match.

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

The last fabrication report lists **47 DRC violations** (4 errors and 43 warnings) and **1 unconnected items**. 2 components lack a verified LCSC order code.

[DRC report](oomp_normalized/oomp/production/data/drc.json) · [Missing order codes](oomp_normalized/oomp/production/bom_missing_lcsc.csv) · [Fabrication outputs](oomp_normalized/oomp/production/)

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/electrolama/tpm-modules)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af098b) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_electrolama_tpm_modules_tpm_module_12pin_spi_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [security](../../navigation/board_pattern/security/README.md) / [tpm](../../navigation/board_pattern/security/tpm/README.md) / [example_0002](../board_pattern_security_tpm/example/example_0002/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Electrolama 12-pin SPI TPM A1 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0248/README.md) |

[SPI header](#circuit-1) | [Trusted platform module](#circuit-2) | [Control bias](#circuit-3) | [VDD rail bypass](#circuit-4)

<a name="circuit-1"></a>
### SPI header · J1 · 2 × 6 · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B1 · SPI header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af098b&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [spi_tpm_12](../../navigation/functional_block/connector/header/spi_tpm_12/README.md) / [example_0001](../functional_block_connector_header_spi_tpm_12/example/example_0001/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [spi](../../navigation/functional_block/connector/spi/README.md) / [header](../../navigation/functional_block/connector/spi/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) / [dual_row](../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | [J1 Conn_02x06_Odd_Even](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_12_pin) |

<a name="circuit-2"></a>
### Trusted platform module · IC1 · Infineon-SLB9670

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Trusted platform module · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af098b&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [security](../../navigation/functional_block/security/README.md) / [trusted_platform_module](../../navigation/functional_block/security/trusted_platform_module/README.md) / [spi](../../navigation/functional_block/security/trusted_platform_module/spi/README.md) / [slb9670](../../navigation/functional_block/security/trusted_platform_module/spi/slb9670/README.md) / [example_0001](../functional_block_security_trusted_platform_module_spi_slb9670/example/example_0001/README.md) | [IC1 Infineon-SLB9670](https://oom.lt/electronic_ic_trusted_platform_module_trusted_platform_module_qfn_32_5_mm_x_5_mm_infineon_slb9670) |

<a name="circuit-3"></a>
### Control bias · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Control bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af098b&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [handshake](../../navigation/functional_block/communication/handshake/README.md) / [spi_tpm_pullups](../../navigation/functional_block/communication/handshake/spi_tpm_pullups/README.md) / [example_0001](../functional_block_communication_handshake_spi_tpm_pullups/example/example_0001/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) · [R3 10k](https://oom.lt/electronic_resistor_0402_10000_ohm) |

<a name="circuit-4"></a>
### VDD rail bypass · C1 · 4u7

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · VDD rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af098b&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [parallel](../../navigation/functional_block/power_supply/bypass/parallel/README.md) / [example_0001](../functional_block_power_supply_bypass_parallel/example/example_0001/README.md) | [C1 4u7](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad) · [C2 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) · [C3 100n](https://oom.lt/electronic_capacitor_0402_100_nano_farad) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 carries SPI, RESET and IRQ to IC1. Three 10 kOhm resistors pull CS, IRQ and RESET to VDD.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Source marked untested. Verify VDD, the fitted SLB9670 variant, exposed pad 33 and the J1.10 key against assembly evidence.
<!-- catalogue-blocks:end -->

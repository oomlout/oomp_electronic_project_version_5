<!-- block-examples:start -->
# Shared configuration flash · W25Q80DV_SOIC-8 · Example 8

[functional_block_memory_flash_spi](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · antmicro / antm_2579e6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PoE to USB-C PD adapter · 2579e6](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B8) | layout_001 | U9, U8, R42, R43, R57, R62, R60, R61, D6, C32, J5, R88 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2579e6 B8">](circuit.svg)

Diagram from 2579e6 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2579e6 | U9 · VCC | Local bypass · C32 C_100n_0402 · Net-(D6-C) to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2579e6&block=B8) |

## Components

W25Q80DV_SOIC-8, 74CBTLV3257_VQFN, R_0R_0402, [electronic_resistor_0402_1000_ohm](https://oom.lt/electronic_resistor_0402_1000_ohm), [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm), [electronic_resistor_0402_1000_ohm](https://oom.lt/electronic_resistor_0402_1000_ohm), R_0R_0402, R_0R_0402, RB521S30T1G, C_100n_0402, Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm, [electronic_resistor_0402_0_ohm](https://oom.lt/electronic_resistor_0402_0_ohm)

First listed board · [2579e6 analysis](../../../../parts/oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_memory_flash_spi_antmicro_antm_2579e6`
<!-- block-examples:end -->

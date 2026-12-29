<!-- block-examples:start -->
# MCP2517FD controller · MCP2517FDT-H/SL · Example 4

[functional_block_communication_can_bus](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_809c12_b2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [CANdiy-FD-Shield_v11 · 809c12](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B2) | layout_001 | IC1, Q1, C3, C4, JP4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 809c12 B2">](circuit.svg)

Diagram from 809c12 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 809c12 | IC1 · VCC | Local bypass · C3 100n · VIO to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B2) |
| 809c12 | IC1 · VCC | Local bypass · C4 2u · VIO to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B2) |

## Components

MCP2517FDT-H/SL, 20MHz, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), 2u, SJ2W

First listed board · [809c12 analysis](../../../../parts/oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_can_bus_watterott_watt_809c12_b2`
<!-- block-examples:end -->

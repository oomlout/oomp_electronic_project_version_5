<!-- block-examples:start -->
# MCP2562FD bus driver · MCP2562FDT-E/SN · Example 5

[functional_block_communication_can_bus](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_809c12_b3_revision_2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [CANdiy-FD-Shield_v11 · 809c12](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B3) | layout_001 | IC3, C1, C2, R2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 809c12 B3">](circuit.svg)

Diagram from 809c12 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 809c12 | IC3 · VCC | Local bypass · C1 100n · 5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B3) |
| 809c12 | IC3 · VCC | Local bypass · C2 2u · 5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=809c12&block=B3) |

## Components

MCP2562FDT-E/SN, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), 2u, [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm)

First listed board · [809c12 analysis](../../../../parts/oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_can_bus_watterott_watt_809c12_b3_revision_2`
<!-- block-examples:end -->

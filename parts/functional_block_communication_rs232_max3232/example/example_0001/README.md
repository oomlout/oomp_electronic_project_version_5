<!-- block-examples:start -->
# DTE transceiver · MAX3232 · Example 1

[functional_block_communication_rs232_max3232](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · dangerous_prototypes / dang_280b17

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Dual RS-232 adapter 1 REV0 · 280b17](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B2) | layout_001 | U1, C1, C2, C3, C4, C5 | proposed |
| [Dual RS-232 adapter 1 REV0 · 280b17](../../../oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B3) | layout_001 | U2, C7, C6, C9, C8, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 280b17 B2">](circuit.svg)

Diagram from 280b17 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 280b17 | U1 · VCC | Local bypass · C1 0.1uF · VOUT to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B2) |
| 280b17 | U2 · VCC | Local bypass · C7 0.1uF · VOUT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=280b17&block=B3) |

## Components

MAX3232, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_470_nano_farad](https://oom.lt/electronic_capacitor_0805_470_nano_farad), [electronic_capacitor_0805_470_nano_farad](https://oom.lt/electronic_capacitor_0805_470_nano_farad), [electronic_capacitor_0805_470_nano_farad](https://oom.lt/electronic_capacitor_0805_470_nano_farad)

First listed board · [280b17 analysis](../../../../parts/oomp_project_github_dangerous_prototypes_bus_pirate5_hardware_rs232_dual_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_rs232_max3232_dangerous_prototypes_dang_280b17`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Charger · MCP73831 · Example 40

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_336e10

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MM Qwiic Carrier Double · 336e10](../../../oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_double_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B1) | layout_001 | U1, C4, C3 | proposed |
| [MM Qwiic Carrier Single · 1ca519](../../../oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_single_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B1) | layout_001 | U1, C4, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 336e10 B1">](circuit.svg)

Diagram from 336e10 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 336e10 | U1 · VBAT | Local bypass · C3 4.7uF · V_BATT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=336e10&block=B1) |
| 1ca519 | U1 · VBAT | Local bypass · C3 4.7uF · V_BATT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ca519&block=B1) |

## Components

MCP73831, [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [336e10 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_qwiic_carrier_mm_qwiic_carrier_double_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_sparkfun_spar_336e10`
<!-- block-examples:end -->

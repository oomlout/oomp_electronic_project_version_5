<!-- block-examples:start -->
# Charger · MCP73833 · Example 2

[functional_block_battery_charger_mcp73833](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_268023

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Li Po Charger Plus · 268023](../../../oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B1) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 268023 B1">](circuit.svg)

Diagram from 268023 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 268023 | U1 · VDD | Local bypass · C1 10uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B1) |
| 268023 | U1 · VBAT | Local bypass · C2 10uF · V_BATT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=268023&block=B1) |

## Components

MCP73833, [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [268023 analysis](../../../../parts/oomp_project_github_sparkfun_li_po_charger_plus_spark_fun_li_po_charger_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73833_sparkfun_spar_268023`
<!-- block-examples:end -->

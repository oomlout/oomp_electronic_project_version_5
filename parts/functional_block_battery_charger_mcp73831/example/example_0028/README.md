<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 28

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_bd5c0a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Micro Lipo Charger · bd5c0a](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_micro_lipo_charger_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd5c0a&block=B1) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on bd5c0a B1">](circuit.svg)

Diagram from bd5c0a · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| bd5c0a | U1 · VDD | Local bypass · C1 10uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd5c0a&block=B1) |
| bd5c0a | U1 · VBAT | Local bypass · C2 10uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd5c0a&block=B1) |

## Components

MCP73831T-2ACI/OT, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [bd5c0a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_micro_lipo_charger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_adafruit_adaf_bd5c0a`
<!-- block-examples:end -->

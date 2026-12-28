<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 16

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_88053a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Micro Lipo · 88053a](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_micro_lipo_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=88053a&block=B1) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 88053a B1">](circuit.svg)

Diagram from 88053a · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 88053a | U1 · VDD | Local bypass · C1 10µF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=88053a&block=B1) |
| 88053a | U1 · VBAT | Local bypass · C2 10µF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=88053a&block=B1) |

## Components

MCP73831T-2ACI/OT, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [88053a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_micro_lipo_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_adafruit_adaf_88053a`
<!-- block-examples:end -->

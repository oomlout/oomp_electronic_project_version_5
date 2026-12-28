<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 29

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c06ff6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit LIPoly Charger BFF · c06ff6](../../../oomp_project_github_adafruit_adafruit_charger_bff_pcb_adafruit_lipoly_charger_bff_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c06ff6&block=B1) | layout_001 | U3, C1, C20 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c06ff6 B1">](circuit.svg)

Diagram from c06ff6 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c06ff6 | U3 · VDD | Local bypass · C1 10µF · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c06ff6&block=B1) |
| c06ff6 | U3 · VBAT | Local bypass · C20 10µF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c06ff6&block=B1) |

## Components

MCP73831T-2ACI/OT, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [c06ff6 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_charger_bff_pcb_adafruit_lipoly_charger_bff_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_adafruit_adaf_c06ff6`
<!-- block-examples:end -->

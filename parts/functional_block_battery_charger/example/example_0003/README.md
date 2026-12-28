<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 3

[functional_block_battery_charger](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_125567

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit protrinket backpack · 125567](../../../oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_protrinket_backpack_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=125567&block=B1) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 125567 B1">](circuit.svg)

Diagram from 125567 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 125567 | U1 · VDD | Local bypass · C1 10µF · VBUS to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=125567&block=B1) |
| 125567 | U1 · VBAT | Local bypass · C2 10µF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=125567&block=B1) |

## Components

MCP73831T-2ACI/OT, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [125567 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_micro_lipo_pcb_adafruit_protrinket_backpack_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_adafruit_adaf_125567`
<!-- block-examples:end -->

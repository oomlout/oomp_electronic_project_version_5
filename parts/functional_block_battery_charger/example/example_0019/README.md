<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 19

[functional_block_battery_charger](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a8b1af

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit FONA 800 Shield · a8b1af](../../../oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8b1af&block=B1) | layout_001 | U2, R3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a8b1af B1">](circuit.svg)

Diagram from a8b1af · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a8b1af | U2 · VDD | Local bypass · C1 10µF · +5V to GND (inferred, 1.75 mm) | [B53](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8b1af&block=B53) |
| a8b1af | U2 · VBAT | Local bypass · C7 100uF · VBAT to GND (inferred, 3.02 mm) | [B51](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8b1af&block=B51) |

## Components

MCP73831T-2ACI/OT, [electronic_resistor_0805_4700_ohm](https://oom.lt/electronic_resistor_0805_4700_ohm)

First listed board · [a8b1af analysis](../../../../parts/oomp_project_github_adafruit_adafruit_fona_800_shield_pcb_adafruit_fona_800_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_adafruit_adaf_a8b1af`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 8

[functional_block_battery_charger](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_44a005

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather Teensy3 Adapter · 44a005](../../../oomp_project_github_adafruit_adafruit_teensy_3_x_feather_adapter_pcb_adafruit_feather_teensy3_adapter_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a005&block=B2) | layout_001 | U3, R8, C3 | proposed |
| [Adafruit Feather Teensy3 Adapter Original · 5c9f01](../../../oomp_project_github_adafruit_adafruit_teensy_3_x_feather_adapter_pcb_adafruit_feather_teensy3_adapter_original_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c9f01&block=B2) | layout_001 | U3, R8, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 44a005 B2">](circuit.svg)

Diagram from 44a005 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 44a005 | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a005&block=B2) |
| 5c9f01 | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c9f01&block=B2) |

## Components

MCP73831T-2ACI/OT, [electronic_resistor_0603_2200_ohm](https://oom.lt/electronic_resistor_0603_2200_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [44a005 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_teensy_3_x_feather_adapter_pcb_adafruit_feather_teensy3_adapter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_adafruit_adaf_44a005`
<!-- block-examples:end -->

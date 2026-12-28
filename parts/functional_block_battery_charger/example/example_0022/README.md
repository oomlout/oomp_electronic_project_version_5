<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 22

[functional_block_battery_charger](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e2d1f7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit HUZZAH32 ESP32 Feather · e2d1f7](../../../oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d1f7&block=B2) | layout_001 | U3, R4, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e2d1f7 B2">](circuit.svg)

Diagram from e2d1f7 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e2d1f7 | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d1f7&block=B2) |

## Components

MCP73831T-2ACI/OT, [electronic_resistor_0603_4700_ohm](https://oom.lt/electronic_resistor_0603_4700_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [e2d1f7 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_adafruit_adaf_e2d1f7`
<!-- block-examples:end -->

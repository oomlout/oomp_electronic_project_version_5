<!-- block-examples:start -->
# Environmental sensor · MCP9808-E/MS · Example 1

[functional_block_sensor_environmental_mcp9808](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_41275e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MCP9808 STEMMA QT · 41275e](../../../oomp_project_github_adafruit_adafruit_mcp9808_breakout_pcb_adafruit_mcp9808_stemma_qt_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41275e&block=B4) | layout_001 | IC1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 41275e B4">](circuit.svg)

Diagram from 41275e · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 41275e | IC1 · VDD | Local bypass · C1 0.1uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41275e&block=B4) |
| 41275e | IC1 · VDD | Local bypass · C2 10uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=41275e&block=B4) |

## Components

MCP9808-E/MS, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [41275e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mcp9808_breakout_pcb_adafruit_mcp9808_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_mcp9808_adafruit_adaf_41275e`
<!-- block-examples:end -->

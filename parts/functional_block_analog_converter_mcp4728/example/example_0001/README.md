<!-- block-examples:start -->
# Converter · MCP4728 · Example 1

[functional_block_analog_converter_mcp4728](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_70cd5c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MCP4728 · 70cd5c](../../../oomp_project_github_adafruit_adafruit_mcp4728_pcb_adafruit_mcp4728_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=70cd5c&block=B1) | layout_001 | IC1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 70cd5c B1">](circuit.svg)

Diagram from 70cd5c · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 70cd5c | IC1 · VDD | Local bypass · C1 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=70cd5c&block=B1) |
| 70cd5c | IC1 · VDD | Local bypass · C2 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=70cd5c&block=B1) |

## Components

MCP4728, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [70cd5c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mcp4728_pcb_adafruit_mcp4728_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_converter_mcp4728_adafruit_adaf_70cd5c`
<!-- block-examples:end -->

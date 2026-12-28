<!-- block-examples:start -->
# Converter · MCP4725A1T-E/CH · Example 1

[functional_block_analog_converter_mcp4725](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_2ec74b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MCP4725 QT · 2ec74b](../../../oomp_project_github_adafruit_adafruit_mcp4725_pcb_adafruit_mcp4725_qt_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ec74b&block=B1) | layout_001 | U1, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2ec74b B1">](circuit.svg)

Diagram from 2ec74b · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2ec74b | U1 · VDD | Local bypass · C3 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ec74b&block=B1) |
| 2ec74b | U1 · VDD | Local bypass · C4 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ec74b&block=B1) |

## Components

MCP4725A1T-E/CH, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [2ec74b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mcp4725_pcb_adafruit_mcp4725_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_converter_mcp4725_adafruit_adaf_2ec74b`
<!-- block-examples:end -->

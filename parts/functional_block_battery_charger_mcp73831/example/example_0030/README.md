<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 30

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_cd4e92

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Metro ESP32 S3 · cd4e92](../../../oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd4e92&block=B1) | layout_001 | U2, R4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on cd4e92 B1">](circuit.svg)

Diagram from cd4e92 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| cd4e92 | U2 · VBAT | Local bypass · C8 10uF · VBAT to GND (inferred, 1.82 mm) | [B49](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd4e92&block=B49) |

## Components

MCP73831T-2ACI/OT, [electronic_resistor_0603_2200_ohm](https://oom.lt/electronic_resistor_0603_2200_ohm)

First listed board · [cd4e92 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_esp32_s3_pcb_adafruit_metro_esp32_s3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_adafruit_adaf_cd4e92`
<!-- block-examples:end -->

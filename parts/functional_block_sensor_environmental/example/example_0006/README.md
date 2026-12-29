<!-- block-examples:start -->
# BMP280 sensing · BMP280 · Example 6

[functional_block_sensor_environmental](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_8d51b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [BMP280-Breakout_v10 · 8d51b3](../../../oomp_project_github_watterott_bmp280_breakout_bmp280_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d51b3&block=B1) | layout_002 | IC2, C3, C4, J1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8d51b3 B1">](circuit.svg)

Diagram from 8d51b3 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8d51b3 | IC2 · VDD | Local bypass · C3 100n · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d51b3&block=B1) |
| 8d51b3 | IC2 · VDDIO | Local bypass · C4 100n · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d51b3&block=B1) |

## Components

BMP280, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), JUMPER2

First listed board · [8d51b3 analysis](../../../../parts/oomp_project_github_watterott_bmp280_breakout_bmp280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_watterott_watt_8d51b3`
<!-- block-examples:end -->

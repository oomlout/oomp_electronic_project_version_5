<!-- block-examples:start -->
# BME680 sensing · BME680 · Example 5

[functional_block_sensor_environmental](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_8cf6b9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [BME680-Breakout_v10 · 8cf6b9](../../../oomp_project_github_watterott_bme680_breakout_bme680_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf6b9&block=B1) | layout_002 | IC1, C1, C2, J1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8cf6b9 B1">](circuit.svg)

Diagram from 8cf6b9 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8cf6b9 | IC1 · VCC | Local bypass · C1 100n · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf6b9&block=B1) |
| 8cf6b9 | IC1 · VCC | Local bypass · C2 100n · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf6b9&block=B1) |

## Components

BME680, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), JUMPER2-0603

First listed board · [8cf6b9 analysis](../../../../parts/oomp_project_github_watterott_bme680_breakout_bme680_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_watterott_watt_8cf6b9`
<!-- block-examples:end -->

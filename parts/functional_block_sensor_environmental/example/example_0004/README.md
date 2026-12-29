<!-- block-examples:start -->
# BME280 sensing · BME280 · Example 4

[functional_block_sensor_environmental](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_543deb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [BME280-Breakout_v10 · 543deb](../../../oomp_project_github_watterott_bme280_breakout_bme280_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=543deb&block=B1) | layout_002 | IC1, C1, C2, J1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 543deb B1">](circuit.svg)

Diagram from 543deb · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 543deb | IC1 · VCC | Local bypass · C1 100n · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=543deb&block=B1) |
| 543deb | IC1 · VCCIO | Local bypass · C2 100n · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=543deb&block=B1) |

## Components

BME280, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), JUMPER2-0603

First listed board · [543deb analysis](../../../../parts/oomp_project_github_watterott_bme280_breakout_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_watterott_watt_543deb`
<!-- block-examples:end -->

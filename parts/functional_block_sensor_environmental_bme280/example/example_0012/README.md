<!-- block-examples:start -->
# Environmental sensor · BME280 · Example 12

[functional_block_sensor_environmental_bme280](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_489b92_b2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [weather bit · 489b92](../../../oomp_project_github_sparkfun_micro_bit_weather_bit_weather_bit_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B2) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 489b92 B2">](circuit.svg)

Diagram from 489b92 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 489b92 | U1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B2) |
| 489b92 | U1 · VDDIO | Local bypass · C2 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=489b92&block=B2) |

## Components

BME280, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [489b92 analysis](../../../../parts/oomp_project_github_sparkfun_micro_bit_weather_bit_weather_bit_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_bme280_sparkfun_spar_489b92_b2`
<!-- block-examples:end -->

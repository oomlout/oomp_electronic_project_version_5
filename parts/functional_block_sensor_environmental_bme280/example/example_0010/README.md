<!-- block-examples:start -->
# Environmental sensor · BME280 · Example 10

[functional_block_sensor_environmental_bme280](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_0322ac

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [sparkfun esp32 environment sensor shield · 0322ac](../../../oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B2) | layout_001 | U1, C1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0322ac B2">](circuit.svg)

Diagram from 0322ac · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0322ac | U1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B2) |
| 0322ac | U1 · VDD | Local bypass · C4 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0322ac&block=B2) |

## Components

BME280, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [0322ac analysis](../../../../parts/oomp_project_github_sparkfun_esp32_environment_sensor_shield_sparkfun_esp32_environment_sensor_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_bme280_sparkfun_spar_0322ac`
<!-- block-examples:end -->

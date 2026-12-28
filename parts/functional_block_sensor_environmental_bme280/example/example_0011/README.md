<!-- block-examples:start -->
# Environmental sensor · BME280 · Example 11

[functional_block_sensor_environmental_bme280](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_39c3ab

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Thing Plus NINA B306 · 39c3ab](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39c3ab&block=B10) | layout_001 | U7, C13, C16 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 39c3ab B10">](circuit.svg)

Diagram from 39c3ab · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 39c3ab | U7 · VDDIO | Local bypass · C13 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39c3ab&block=B10) |
| 39c3ab | U7 · VDD | Local bypass · C16 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=39c3ab&block=B10) |

## Components

BME280, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [39c3ab analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_nina_b306_spark_fun_thing_plus_nina_b306_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_bme280_sparkfun_spar_39c3ab`
<!-- block-examples:end -->

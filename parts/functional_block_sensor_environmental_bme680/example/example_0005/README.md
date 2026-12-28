<!-- block-examples:start -->
# Environmental sensor · BME680 · Example 5

[functional_block_sensor_environmental_bme680](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_02bc7c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Watershed Monitor · 02bc7c](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B12) | layout_001 | U5, C7, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 02bc7c B12">](circuit.svg)

Diagram from 02bc7c · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 02bc7c | U5 · VDDIO | Local bypass · C7 0.1uF · VOUT to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B12) |
| 02bc7c | U5 · VDD | Local bypass · C8 0.1uF · VOUT to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B12) |

## Components

BME680, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [02bc7c analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_bme680_sparkfun_spar_02bc7c`
<!-- block-examples:end -->

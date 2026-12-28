<!-- block-examples:start -->
# Environmental sensor · BME280 · Example 14

[functional_block_sensor_environmental_bme280](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_91f4a3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun ENS160 BME280 Breakout · 91f4a3](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B5) | layout_001 | U3, C1, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 91f4a3 B5">](circuit.svg)

Diagram from 91f4a3 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 91f4a3 | U3 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B5) |
| 91f4a3 | U3 · VDDIO | Local bypass · C6 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3&block=B5) |

## Components

BME280, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [91f4a3 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_bme280_sparkfun_spar_91f4a3`
<!-- block-examples:end -->

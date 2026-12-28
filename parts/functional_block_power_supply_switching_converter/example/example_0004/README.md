<!-- block-examples:start -->
# Switching converter · AP63357 · Example 4

[functional_block_power_supply_switching_converter](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_2ae693

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ESP32 BLDC Motor Driver · 2ae693](../../../oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/README.md#inside-the-board) | [B69](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ae693&block=B69) | layout_001 | U6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2ae693 B69">](circuit.svg)

Diagram from 2ae693 · B69. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2ae693 | U6 · VIN | Input bypass · C13 10uF · 5V to GND (inferred, 3.32 mm) | [B63](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ae693&block=B63) |
| 2ae693 | U6 · VIN | Input bypass · C14 10uF · 5V to GND (inferred, 1.79 mm) | [B64](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2ae693&block=B64) |

## Components

AP63357

First listed board · [2ae693 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_io_t_brushless_motor_driver_esp32_bldc_motor_driver_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_sparkfun_spar_2ae693`
<!-- block-examples:end -->

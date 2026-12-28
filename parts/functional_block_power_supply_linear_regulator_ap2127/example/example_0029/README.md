<!-- block-examples:start -->
# Linear regulator · AP2127K-1.8V · Example 29

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_8be24d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SGP30 Breakout · 8be24d](../../../oomp_project_github_sparkfun_spark_fun_air_quality_sensor_sgp30_sgp30_breakout_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8be24d&block=B6) | [layout_001](layout_001/README.md) | U2, C1, C2 | proposed |
| [Artemis Dev Kit · a081ce](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a081ce&block=B12) | [layout_002](layout_002/README.md) | U4, C18, C19 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8be24d B6">](circuit.svg)

Diagram from 8be24d · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8be24d | U2 · IN | Input bypass · C1 1.0uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8be24d&block=B6) |
| 8be24d | U2 · OUT | Output bypass · C2 1.0uF · 1.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8be24d&block=B6) |
| a081ce | U4 · IN | Input bypass · C18 1.0uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a081ce&block=B12) |
| a081ce | U4 · OUT | Output bypass · C19 1.0uF · 1.8V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a081ce&block=B12) |

## Components

AP2127K-1.8V, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [8be24d analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_air_quality_sensor_sgp30_sgp30_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_sparkfun_spar_8be24d`
<!-- block-examples:end -->

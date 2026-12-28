<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 83

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_7a2636

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun IMU Fusion Board · 7a2636](../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a2636&block=B2) | layout_001 | U3, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7a2636 B2">](circuit.svg)

Diagram from 7a2636 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7a2636 | U3 · IN | Input bypass · C8 10uF · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a2636&block=B2) |
| 7a2636 | U3 · OUT | Output bypass · C9 10uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a2636&block=B2) |

## Components

3.3V, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [7a2636 analysis](../../../../parts/oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_7a2636`
<!-- block-examples:end -->

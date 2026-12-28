<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD2 · Example 68

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_55b93e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun GPS Evaluation Board GP 2106 · 55b93e](../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B6) | layout_001 | U2, C3, C2, C4, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 55b93e B6">](circuit.svg)

Diagram from 55b93e · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 55b93e | U2 · IN | Input bypass · C3 0.1uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B6) |
| 55b93e | U2 · IN | Input bypass · C4 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B6) |
| 55b93e | U2 · OUT | Output bypass · C1 1uF · 1.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B6) |
| 55b93e | U2 · OUT | Output bypass · C2 10uF · 1.8V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=55b93e&block=B6) |

## Components

V_REG_LDOSMD2, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [55b93e analysis](../../../../parts/oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_55b93e`
<!-- block-examples:end -->

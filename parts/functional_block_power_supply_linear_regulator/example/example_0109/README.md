<!-- block-examples:start -->
# Linear regulator · 3.3V_REG · Example 109

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_d48ffd

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun IR Thermometer Eval MLX90614 · d48ffd](../../../oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B6) | layout_001 | U3, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d48ffd B6">](circuit.svg)

Diagram from d48ffd · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d48ffd | U3 · IN | Input bypass · C3 0.1uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B6) |
| d48ffd | U3 · IN | Input bypass · C4 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d48ffd&block=B6) |

## Components

3.3V_REG, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [d48ffd analysis](../../../../parts/oomp_project_github_sparkfun_ir_thermometer_evaluation_board_mlx90614_spark_fun_ir_thermometer_eval_mlx90614_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_d48ffd`
<!-- block-examples:end -->

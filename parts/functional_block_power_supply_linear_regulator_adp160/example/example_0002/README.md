<!-- block-examples:start -->
# Linear regulator · ADP160 · Example 2

[functional_block_power_supply_linear_regulator_adp160](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_261146

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Simblee Breakout · 261146](../../../oomp_project_github_sparkfun_spark_fun_simblee_breakout_board_spark_fun_simblee_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=261146&block=B1) | layout_001 | U1, C3, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 261146 B1">](circuit.svg)

Diagram from 261146 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 261146 | U1 · VIN | Input bypass · C3 1.0uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=261146&block=B1) |
| 261146 | U1 · VOUT | Output bypass · C2 1.0uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=261146&block=B1) |

## Components

ADP160, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [261146 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_simblee_breakout_board_spark_fun_simblee_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adp160_sparkfun_spar_261146`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · 1.8V · Example 32

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_ab76dc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Tensor Flow Ambiq Apollo3 · ab76dc](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab76dc&block=B9) | layout_001 | U3, C22, C23 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ab76dc B9">](circuit.svg)

Diagram from ab76dc · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ab76dc | U3 · IN | Input bypass · C22 1.0uF · VDD to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab76dc&block=B9) |
| ab76dc | U3 · OUT | Output bypass · C23 1.0uF · 1.8V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab76dc&block=B9) |

## Components

1.8V, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [ab76dc analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_sparkfun_spar_ab76dc`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 75

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_114d07

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun ESLOV to Qwiic Bridge · 114d07](../../../oomp_project_github_sparkfun_spark_fun_eslov_to_qwiic_bridge_spark_fun_eslov_to_qwiic_bridge_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=114d07&block=B2) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 114d07 B2">](circuit.svg)

Diagram from 114d07 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 114d07 | U1 · IN | Input bypass · C1 1.0uF · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=114d07&block=B2) |
| 114d07 | U1 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=114d07&block=B2) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [114d07 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_eslov_to_qwiic_bridge_spark_fun_eslov_to_qwiic_bridge_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_114d07`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 137

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c822b8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic Micro SAMD21 E · c822b8](../../../oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B7) | layout_001 | U1, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c822b8 B7">](circuit.svg)

Diagram from c822b8 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c822b8 | U1 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B7) |
| c822b8 | U1 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c822b8&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [c822b8 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_micro_samd21_e_spark_fun_qwiic_micro_samd21_e_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_c822b8`
<!-- block-examples:end -->

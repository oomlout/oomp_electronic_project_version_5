<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 138

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c92542

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Variable Load · c92542](../../../oomp_project_github_sparkfun_variable_load_variable_load_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c92542&block=B4) | layout_001 | U2, C13, C14 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c92542 B4">](circuit.svg)

Diagram from c92542 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c92542 | U2 · IN | Input bypass · C14 1.0uF · 5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c92542&block=B4) |
| c92542 | U2 · OUT | Output bypass · C13 1.0uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c92542&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [c92542 analysis](../../../../parts/oomp_project_github_sparkfun_variable_load_variable_load_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_c92542`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 145

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e43454

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [sparkfun 9dof razor imu · e43454](../../../oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43454&block=B8) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e43454 B8">](circuit.svg)

Diagram from e43454 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e43454 | U1 · IN | Input bypass · C1 1.0uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43454&block=B8) |
| e43454 | U1 · OUT | Output bypass · C2 2.2uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e43454&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [e43454 analysis](../../../../parts/oomp_project_github_sparkfun_9_dof_razor_imu_sparkfun_9dof_razor_imu_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_e43454`
<!-- block-examples:end -->

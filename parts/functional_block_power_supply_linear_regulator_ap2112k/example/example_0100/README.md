<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 100

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_6411bb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun STM32 Thing Plus · 6411bb](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb&block=B10) | [layout_001](layout_001/README.md) | U2, C1, C2 | proposed |
| [Artemis Thing Plus · 267692](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267692&block=B10) | [layout_002](layout_002/README.md) | U2, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6411bb B10">](circuit.svg)

Diagram from 6411bb · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6411bb | U2 · IN | Input bypass · C1 1.0uF · VIN to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb&block=B10) |
| 6411bb | U2 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb&block=B10) |
| 267692 | U2 · IN | Input bypass · C4 1.0uF · VIN to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267692&block=B10) |
| 267692 | U2 · OUT | Output bypass · C5 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267692&block=B10) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [6411bb analysis](../../../../parts/oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_6411bb`
<!-- block-examples:end -->

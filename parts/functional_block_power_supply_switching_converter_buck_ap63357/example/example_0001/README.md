<!-- block-examples:start -->
# Switching converter · AP63357 · Example 1

[functional_block_power_supply_switching_converter_buck_ap63357](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_778ebc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Buck Regulator AP63357 DV 7 Baby Buck5 V · 778ebc](../../../oomp_project_github_sparkfun_spark_fun_buck_regulator_ap63357_dv_7_spark_fun_buck_regulator_ap63357_dv_7_baby_buck5_v_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=778ebc&block=B1) | [layout_001](layout_001/README.md) | U1, L1, C2, C5, C6, C3, C4 | proposed |
| [Spark Fun Buck Regulator AP63357 DV 7 Buck5 V · 5d081c](../../../oomp_project_github_sparkfun_spark_fun_buck_regulator_ap63357_dv_7_spark_fun_buck_regulator_ap63357_dv_7_buck5_v_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d081c&block=B1) | [layout_002](layout_002/README.md) | U1, L1, C2, C5, C6, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 778ebc B1">](circuit.svg)

Diagram from 778ebc · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 778ebc | U1 · VIN | Input bypass · C5 4.7uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=778ebc&block=B1) |
| 778ebc | U1 · VIN | Input bypass · C6 4.7uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=778ebc&block=B1) |
| 5d081c | U1 · VIN | Input bypass · C5 4.7uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d081c&block=B1) |
| 5d081c | U1 · VIN | Input bypass · C6 4.7uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d081c&block=B1) |

## Components

AP63357, 6.8UH, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_4_7_micro_farad](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad), [electronic_capacitor_0805_4_7_micro_farad](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [778ebc analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_buck_regulator_ap63357_dv_7_spark_fun_buck_regulator_ap63357_dv_7_baby_buck5_v_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_buck_ap63357_sparkfun_spar_778ebc`
<!-- block-examples:end -->

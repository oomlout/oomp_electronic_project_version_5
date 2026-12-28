<!-- block-examples:start -->
# Linear regulator · RT9080-33GJ5 · Example 24

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b96645

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Thing Plus - RP2350 (Ding and Dent) · b96645](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B11) | layout_001 | U3, C1, C13, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b96645 B11">](circuit.svg)

Diagram from b96645 · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b96645 | U3 · IN | Input bypass · C1 2.2uF · VIN to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B11) |
| b96645 | U3 · IN | Input bypass · C13 2.2uF · VIN to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B11) |
| b96645 | U3 · OUT | Output bypass · C2 2.2uF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b96645&block=B11) |

## Components

RT9080-33GJ5, [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [b96645 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_rp2350_spark_fun_thing_plus_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_b96645`
<!-- block-examples:end -->

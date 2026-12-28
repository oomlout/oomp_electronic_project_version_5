<!-- block-examples:start -->
# Linear regulator · RT9080-33GJ5 · Example 28

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c6430b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Thing Plus - RA6M5 · c6430b](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6430b&block=B8) | layout_001 | U4, C21, C14, C16, C24 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c6430b B8">](circuit.svg)

Diagram from c6430b · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c6430b | U4 · IN | Input bypass · C14 2.2uF · VIN to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6430b&block=B8) |
| c6430b | U4 · IN | Input bypass · C20 10uF · VIN to GND (inferred, 2.70 mm) | [B59](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6430b&block=B59) |
| c6430b | U4 · OUT | Output bypass · C16 2.2uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6430b&block=B8) |
| c6430b | U4 · OUT | Output bypass · C21 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6430b&block=B8) |
| c6430b | U4 · OUT | Output bypass · C24 47uF/6.3V · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c6430b&block=B8) |

## Components

RT9080-33GJ5, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad), [electronic_capacitor_0805_47_micro_farad](https://oom.lt/electronic_capacitor_0805_47_micro_farad)

First listed board · [c6430b analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_ra6_m5_spark_fun_thing_plus_ra6_m5_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_c6430b`
<!-- block-examples:end -->

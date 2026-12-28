<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 111

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_842db6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Mini GPS Shield · 842db6](../../../oomp_project_github_sparkfun_mini_gps_shield_spark_fun_mini_gps_shield_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B2) | layout_001 | U3, C5, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 842db6 B2">](circuit.svg)

Diagram from 842db6 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 842db6 | U3 · IN | Input bypass · C5 1.0uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B2) |
| 842db6 | U3 · OUT | Output bypass · C6 2.2uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=842db6&block=B2) |

## Components

AP2112K-3.3V, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [842db6 analysis](../../../../parts/oomp_project_github_sparkfun_mini_gps_shield_spark_fun_mini_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_842db6`
<!-- block-examples:end -->

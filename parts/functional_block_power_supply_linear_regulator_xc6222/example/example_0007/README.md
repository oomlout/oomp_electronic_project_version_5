<!-- block-examples:start -->
# Linear regulator · XC6222B331MR-G · Example 7

[functional_block_power_supply_linear_regulator_xc6222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b441a6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Reference Station · b441a6](../../../oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b441a6&block=B9) | layout_001 | U3, C7, C6, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b441a6 B9">](circuit.svg)

Diagram from b441a6 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b441a6 | U3 · IN | Input bypass · C8 2.2uF · 5V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b441a6&block=B9) |
| b441a6 | U3 · IN | Input bypass · C9 2.2uF · 5V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b441a6&block=B9) |
| b441a6 | U3 · OUT | Output bypass · C6 2.2uF · 3.3V_SW to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b441a6&block=B9) |
| b441a6 | U3 · OUT | Output bypass · C7 0.1uF · 3.3V_SW to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b441a6&block=B9) |

## Components

XC6222B331MR-G, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [b441a6 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_rtk_reference_station_reference_station_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_xc6222_sparkfun_spar_b441a6`
<!-- block-examples:end -->

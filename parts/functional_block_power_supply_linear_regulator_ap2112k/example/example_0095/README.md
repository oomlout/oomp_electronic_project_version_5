<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 95

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_4afdf5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun GNSS Timing ZED F9 T · 4afdf5](../../../oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4afdf5&block=B12) | layout_001 | U5, C12, C7, C11, C13, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4afdf5 B12">](circuit.svg)

Diagram from 4afdf5 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4afdf5 | U5 · IN | Input bypass · C13 1.0uF · 5V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4afdf5&block=B12) |
| 4afdf5 | U5 · OUT | Output bypass · C11 1.0uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4afdf5&block=B12) |
| 4afdf5 | U5 · OUT | Output bypass · C12 0.1uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4afdf5&block=B12) |
| 4afdf5 | U5 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4afdf5&block=B12) |
| 4afdf5 | U5 · OUT | Output bypass · C7 0.1uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4afdf5&block=B12) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [4afdf5 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_gnss_timing_zed_f9_t_spark_fun_gnss_timing_zed_f9_t_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_4afdf5`
<!-- block-examples:end -->

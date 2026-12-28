<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 30

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c9636b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [GNSS DAN-F10N · c9636b](../../../oomp_project_github_sparkfun_spark_fun_gnss_dan_f10_n_gnss_dan_f10n_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9636b&block=B5) | layout_001 | U3, C14, C16, C7, C15, C17 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c9636b B5">](circuit.svg)

Diagram from c9636b · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c9636b | U3 · VIN | Input bypass · C14 0.1uF · VDD to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9636b&block=B5) |
| c9636b | U3 · VIN | Input bypass · C7 1.0uF · VDD to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9636b&block=B5) |
| c9636b | U3 · VOUT | Output bypass · C15 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9636b&block=B5) |
| c9636b | U3 · VOUT | Output bypass · C16 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9636b&block=B5) |
| c9636b | U3 · VOUT | Output bypass · C17 33pF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c9636b&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_33_pico_farad](https://oom.lt/electronic_capacitor_0603_33_pico_farad)

First listed board · [c9636b analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_gnss_dan_f10_n_gnss_dan_f10n_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_c9636b`
<!-- block-examples:end -->

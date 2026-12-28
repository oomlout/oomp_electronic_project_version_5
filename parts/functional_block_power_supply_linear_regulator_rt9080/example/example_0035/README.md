<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 35

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_eea23a_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Fingerprint Sensor - FPC2534 (Qwiic) · eea23a](../../../oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eea23a&block=B5) | layout_001 | U2, C3, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on eea23a B5">](circuit.svg)

Diagram from eea23a · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| eea23a | U2 · VIN | Input bypass · C2 10uF · VBUS to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eea23a&block=B5) |
| eea23a | U2 · VIN | Input bypass · C3 1.0uF · VBUS to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eea23a&block=B5) |
| eea23a | U2 · VOUT | Output bypass · C4 1.0uF · 3.3V to GND (inferred, 1.88 mm) | [B22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eea23a&block=B22) |
| eea23a | U2 · VOUT | Output bypass · C5 10uF · 3.3V to GND (inferred, 3.47 mm) | [B23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=eea23a&block=B23) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [eea23a analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_fingerprint_sensor_fpc2534_spark_fun_qwiic_fingerprint_sensor_fpc2534_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_sparkfun_spar_eea23a_b5`
<!-- block-examples:end -->

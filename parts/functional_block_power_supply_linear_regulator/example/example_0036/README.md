<!-- block-examples:start -->
# Linear regulator · SE5218 · Example 36

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_a7b7f4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [LSM9DS1TR IMU · a7b7f4](../../../oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7b7f4&block=B5) | [layout_001](layout_001/README.md) | U3, C7 | proposed |
| [LTR-507ALS Breakout · 059356](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=059356&block=B5) | [layout_002](layout_002/README.md) | U3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a7b7f4 B5">](circuit.svg)

Diagram from a7b7f4 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a7b7f4 | U3 · VOUT | Output bypass · C7 2u2 · 3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7b7f4&block=B5) |
| 059356 | U3 · VOUT | Output bypass · C4 2u2 · 3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=059356&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [a7b7f4 analysis](../../../../parts/oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_soldered_electronics_sold_a7b7f4`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Motion sensor · LSM9DS1TR · Example 1

[functional_block_sensor_motion_lsm9ds1tr](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_a7b7f4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [LSM9DS1TR IMU · a7b7f4](../../../oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7b7f4&block=B6) | layout_001 | U2, C1, C5, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a7b7f4 B6">](circuit.svg)

Diagram from a7b7f4 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a7b7f4 | U2 · VDDIO | Local bypass · C1 100n · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7b7f4&block=B6) |
| a7b7f4 | U2 · VDD | Local bypass · C3 10u · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7b7f4&block=B6) |
| a7b7f4 | U2 · VDDIO | Local bypass · C5 100n · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7b7f4&block=B6) |

## Components

[electronic_sensor_imu_lga_24_st_lsm9ds1tr](https://oom.lt/electronic_sensor_imu_lga_24_st_lsm9ds1tr), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [a7b7f4 analysis](../../../../parts/oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm9ds1tr_soldered_electronics_sold_a7b7f4`
<!-- block-examples:end -->

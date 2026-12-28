<!-- block-examples:start -->
# Motion sensor · LSM9DS1 · Example 2

[functional_block_sensor_motion_lsm9ds1](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_04c8a8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Photon IMU Shield · 04c8a8](../../../oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B2) | layout_001 | U1, C1, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 04c8a8 B2">](circuit.svg)

Diagram from 04c8a8 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 04c8a8 | U1 · VDD | Local bypass · C1 0.1uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B2) |
| 04c8a8 | U1 · VDDIO | Local bypass · C2 0.1uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B2) |
| 04c8a8 | U1 · VDD | Local bypass · C4 10uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8&block=B2) |

## Components

LSM9DS1, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [04c8a8 analysis](../../../../parts/oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm9ds1_sparkfun_spar_04c8a8`
<!-- block-examples:end -->

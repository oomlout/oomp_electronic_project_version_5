<!-- block-examples:start -->
# Motion sensor · BNO080 · Example 2

[functional_block_sensor_motion_bno080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b7dc4d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic IMU Bonobo · b7dc4d](../../../oomp_project_github_sparkfun_qwiic_imu_bno080_qwiic_imu_bonobo_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7dc4d&block=B4) | layout_001 | U2, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b7dc4d B4">](circuit.svg)

Diagram from b7dc4d · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b7dc4d | U2 · VDDIO | Local bypass · C2 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7dc4d&block=B4) |
| b7dc4d | U2 · VDD | Local bypass · C4 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7dc4d&block=B4) |

## Components

BNO080, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [b7dc4d analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_imu_bno080_qwiic_imu_bonobo_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_bno080_sparkfun_spar_b7dc4d`
<!-- block-examples:end -->

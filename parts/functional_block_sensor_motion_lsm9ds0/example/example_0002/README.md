<!-- block-examples:start -->
# Motion sensor · LSM9DS0 · Example 2

[functional_block_sensor_motion_lsm9ds0](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_929288

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [9dof block · 929288](../../../oomp_project_github_sparkfun_edison_9_dof_block_9dof_block_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B2) | layout_001 | U1, C3, C4, C5, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 929288 B2">](circuit.svg)

Diagram from 929288 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 929288 | U1 · VDD | Local bypass · C3 1.0uF · 3.3V_LOCAL to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B2) |
| 929288 | U1 · VDD | Local bypass · C4 0.1uF · 3.3V_LOCAL to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B2) |

## Components

LSM9DS0, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [929288 analysis](../../../../parts/oomp_project_github_sparkfun_edison_9_dof_block_9dof_block_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm9ds0_sparkfun_spar_929288`
<!-- block-examples:end -->

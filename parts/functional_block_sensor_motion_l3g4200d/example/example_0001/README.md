<!-- block-examples:start -->
# Motion sensor · L3G4200D · Example 1

[functional_block_sensor_motion_l3g4200d](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e8b4db

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Gyro Breakout L3 G4200 D · e8b4db](../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B2) | layout_001 | U1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e8b4db B2">](circuit.svg)

Diagram from e8b4db · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e8b4db | U1 · VDD | Local bypass · C1 0.1uF · VCC to GND (inferred, 2.18 mm) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B9) |
| e8b4db | U1 · VDD | Local bypass · C2 10uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db&block=B2) |

## Components

L3G4200D, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [e8b4db analysis](../../../../parts/oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_l3g4200d_sparkfun_spar_e8b4db`
<!-- block-examples:end -->

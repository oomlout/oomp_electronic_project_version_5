<!-- block-examples:start -->
# Motion sensor · LPY5XXX · Example 1

[functional_block_sensor_motion_lpy5xxx](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_42e4be

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Gyro Breakout LPY503 AL · 42e4be](../../../oomp_project_github_sparkfun_gyro_breakout_lpy503_al_spark_fun_gyro_breakout_lpy503_al_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B4) | layout_001 | U1, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 42e4be B4">](circuit.svg)

Diagram from 42e4be · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 42e4be | U1 · VDD | Local bypass · C3 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B4) |
| 42e4be | U1 · VDD | Local bypass · C4 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42e4be&block=B4) |

## Components

LPY5XXX, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [42e4be analysis](../../../../parts/oomp_project_github_sparkfun_gyro_breakout_lpy503_al_spark_fun_gyro_breakout_lpy503_al_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lpy5xxx_sparkfun_spar_42e4be`
<!-- block-examples:end -->

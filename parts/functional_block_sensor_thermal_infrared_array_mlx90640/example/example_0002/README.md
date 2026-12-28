<!-- block-examples:start -->
# Thermal sensor · 110DEG · Example 2

[functional_block_sensor_thermal_infrared_array_mlx90640](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_4c5606

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Qwiic MLX90640 · 4c5606](../../../oomp_project_github_sparkfun_qwiic_ir_array_mlx90640_sparkfun_mlx90640_qwiic_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c5606&block=B2) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4c5606 B2">](circuit.svg)

Diagram from 4c5606 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4c5606 | U1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c5606&block=B2) |
| 4c5606 | U1 · VDD | Local bypass · C2 1.0uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c5606&block=B2) |

## Components

110DEG, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [4c5606 analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_ir_array_mlx90640_sparkfun_mlx90640_qwiic_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_thermal_infrared_array_mlx90640_sparkfun_spar_4c5606`
<!-- block-examples:end -->

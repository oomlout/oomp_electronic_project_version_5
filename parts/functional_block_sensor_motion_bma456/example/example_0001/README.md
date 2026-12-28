<!-- block-examples:start -->
# Motion sensor · BMA456 · Example 1

[functional_block_sensor_motion_bma456](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_256672

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SparkFun Triple Axis Accelerometer Breakout - BMA456 (Qwiic) · 256672](../../../oomp_project_github_sparkfun_spark_fun_qwiic_bma456_accelerometer_qwiic_bma456_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=256672&block=B2) | layout_001 | U1, C1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 256672 B2">](circuit.svg)

Diagram from 256672 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 256672 | U1 · VDD | Local bypass · C1 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=256672&block=B2) |
| 256672 | U1 · VDDIO | Local bypass · C4 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=256672&block=B2) |

## Components

BMA456, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [256672 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_bma456_accelerometer_qwiic_bma456_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_bma456_sparkfun_spar_256672`
<!-- block-examples:end -->

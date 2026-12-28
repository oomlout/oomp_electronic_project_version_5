<!-- block-examples:start -->
# Buffer · I²C · PCA9615 · Example 2

[functional_block_communication_i2c_buffer_pca9615](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_893dfb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic Bus Midpoint · 893dfb](../../../oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B1) | layout_001 | U1, C1, C2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 893dfb B1">](circuit.svg)

Diagram from 893dfb · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 893dfb | U1 · VDDA | Local bypass · C1 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B1) |
| 893dfb | U1 · VDDA | Local bypass · C2 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B1) |
| 893dfb | U1 · VDDA | Local bypass · C3 1.0uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B1) |
| 893dfb | U1 · VDDA | Local bypass · C4 1.0uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=893dfb&block=B1) |

## Components

PCA9615, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [893dfb analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_bus_mid_point_spark_fun_qwiic_bus_midpoint_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_i2c_buffer_pca9615_sparkfun_spar_893dfb`
<!-- block-examples:end -->

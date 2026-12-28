<!-- block-examples:start -->
# Buffer · I²C · PCA9615 · Example 1

[functional_block_communication_i2c_buffer_pca9615](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_090baa

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Differential I2 C Breakout PCA9615 Qwiic · 090baa](../../../oomp_project_github_sparkfun_spark_fun_differential_i2_c_breakout_pca9615_qwiic_spark_fun_differential_i2_c_breakout_pca9615_qwiic_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B1) | layout_001 | U1, C1, C3, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 090baa B1">](circuit.svg)

Diagram from 090baa · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 090baa | U1 · VDDA | Local bypass · C1 0.1uF · VDD_A to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B1) |
| 090baa | U1 · VDDA | Local bypass · C3 1.0uF · VDD_A to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=090baa&block=B1) |

## Components

PCA9615, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [090baa analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_differential_i2_c_breakout_pca9615_qwiic_spark_fun_differential_i2_c_breakout_pca9615_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_i2c_buffer_pca9615_sparkfun_spar_090baa`
<!-- block-examples:end -->

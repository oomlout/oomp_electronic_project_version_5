<!-- block-examples:start -->
# Buffer · I²C · PCA9615 · Example 3

[functional_block_communication_i2c_buffer_pca9615](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_af47ff

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic Bus Endpoint · af47ff](../../../oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B1) | layout_001 | U1, C1, C2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on af47ff B1">](circuit.svg)

Diagram from af47ff · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| af47ff | U1 · VDDA | Local bypass · C1 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B1) |
| af47ff | U1 · VDDA | Local bypass · C3 1.0uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af47ff&block=B1) |

## Components

PCA9615, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [af47ff analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_bus_end_point_spark_fun_qwiic_bus_endpoint_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_i2c_buffer_pca9615_sparkfun_spar_af47ff`
<!-- block-examples:end -->

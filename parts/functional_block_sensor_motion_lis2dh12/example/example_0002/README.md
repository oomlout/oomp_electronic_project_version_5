<!-- block-examples:start -->
# Motion sensor · LIS2DH12 · Example 2

[functional_block_sensor_motion_lis2dh12](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_ab76dc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Tensor Flow Ambiq Apollo3 · ab76dc](../../../oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab76dc&block=B10) | layout_001 | U2, C20, C21, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ab76dc B10">](circuit.svg)

Diagram from ab76dc · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ab76dc | U2 · VDD | Local bypass · C20 0.1uF · VDD to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab76dc&block=B10) |
| ab76dc | U2 · VDD | Local bypass · C21 10uF · VDD to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab76dc&block=B10) |
| ab76dc | U2 · VDD | Local bypass · C4 10uF · VDD to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab76dc&block=B10) |

## Components

LIS2DH12, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [ab76dc analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_edge_spark_fun_tensor_flow_ambiq_apollo3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lis2dh12_sparkfun_spar_ab76dc`
<!-- block-examples:end -->

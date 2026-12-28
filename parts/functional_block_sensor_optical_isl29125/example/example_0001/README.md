<!-- block-examples:start -->
# Optical sensor · ISL29125 · Example 1

[functional_block_sensor_optical_isl29125](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b67540

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun ISL29125 Breakout · b67540](../../../oomp_project_github_sparkfun_isl29125_breakout_spark_fun_isl29125_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b67540&block=B2) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b67540 B2">](circuit.svg)

Diagram from b67540 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b67540 | U1 · VDD | Local bypass · C1 0.1uF · Net-(U1-VDD) to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b67540&block=B2) |
| b67540 | U1 · VDD | Local bypass · C2 1.0uF · Net-(U1-VDD) to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b67540&block=B2) |

## Components

ISL29125, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [b67540 analysis](../../../../parts/oomp_project_github_sparkfun_isl29125_breakout_spark_fun_isl29125_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_isl29125_sparkfun_spar_b67540`
<!-- block-examples:end -->

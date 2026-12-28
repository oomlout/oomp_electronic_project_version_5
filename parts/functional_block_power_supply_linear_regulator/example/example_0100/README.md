<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 100

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a5d2cd

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Venus GPS Logger · a5d2cd](../../../oomp_project_github_sparkfun_venus_gps_logger_sma_spark_fun_venus_gps_logger_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B3) | layout_001 | U3, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a5d2cd B3">](circuit.svg)

Diagram from a5d2cd · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a5d2cd | U3 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B3) |
| a5d2cd | U3 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a5d2cd&block=B3) |

## Components

V_REG_LDOSMD, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [a5d2cd analysis](../../../../parts/oomp_project_github_sparkfun_venus_gps_logger_sma_spark_fun_venus_gps_logger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_a5d2cd`
<!-- block-examples:end -->

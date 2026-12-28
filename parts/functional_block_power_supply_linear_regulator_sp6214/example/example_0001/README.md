<!-- block-examples:start -->
# Linear regulator · 1.8V/100mA · Example 1

[functional_block_power_supply_linear_regulator_sp6214](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_02bc7c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Watershed Monitor · 02bc7c](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B11) | layout_001 | U7, C10, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 02bc7c B11">](circuit.svg)

Diagram from 02bc7c · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 02bc7c | U7 · IN | Input bypass · C9 1.0uF · VOUT to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B11) |
| 02bc7c | U7 · OUT | Output bypass · C10 1.0uF · 1.8V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B11) |

## Components

1.8V/100mA, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [02bc7c analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sp6214_sparkfun_spar_02bc7c`
<!-- block-examples:end -->

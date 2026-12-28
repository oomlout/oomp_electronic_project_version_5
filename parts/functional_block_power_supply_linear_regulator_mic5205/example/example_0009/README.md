<!-- block-examples:start -->
# Linear regulator · MIC5205 3.3V · Example 9

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_6b229a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Micro View · 6b229a](../../../oomp_project_github_sparkfun_micro_view_spark_fun_micro_view_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B4) | layout_001 | U1, C3, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6b229a B4">](circuit.svg)

Diagram from 6b229a · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6b229a | U1 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B4) |
| 6b229a | U1 · OUT | Output bypass · C3 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b229a&block=B4) |

## Components

MIC5205 3.3V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [6b229a analysis](../../../../parts/oomp_project_github_sparkfun_micro_view_spark_fun_micro_view_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_6b229a`
<!-- block-examples:end -->

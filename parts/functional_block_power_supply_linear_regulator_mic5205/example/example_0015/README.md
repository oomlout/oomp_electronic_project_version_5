<!-- block-examples:start -->
# Linear regulator · MIC52053.3V · Example 15

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_929288

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [9dof block · 929288](../../../oomp_project_github_sparkfun_edison_9_dof_block_9dof_block_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B1) | layout_001 | U4, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 929288 B1">](circuit.svg)

Diagram from 929288 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 929288 | U4 · IN | Input bypass · C1 1.0uF · VSYS to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B1) |
| 929288 | U4 · OUT | Output bypass · C2 10uF · 3.3V_LOCAL to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=929288&block=B1) |

## Components

MIC52053.3V, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [929288 analysis](../../../../parts/oomp_project_github_sparkfun_edison_9_dof_block_9dof_block_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_929288`
<!-- block-examples:end -->

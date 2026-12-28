<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 64

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_4cdfb9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Blue SMi RF Chip Ant · 4cdfb9](../../../oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B5) | layout_001 | U3, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4cdfb9 B5">](circuit.svg)

Diagram from 4cdfb9 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4cdfb9 | U3 · IN | Input bypass · C1 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B5) |
| 4cdfb9 | U3 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4cdfb9&block=B5) |

## Components

3.3V, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [4cdfb9 analysis](../../../../parts/oomp_project_github_sparkfun_blue_smi_rf_blue_smi_rf_chip_ant_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_4cdfb9`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · MIC5205-3.3V (150mA) · Example 1

[functional_block_power_supply_linear_regulator_mic520533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_0020e4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [arduino block · 0020e4](../../../oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B6) | layout_001 | U1, C13, C19 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0020e4 B6">](circuit.svg)

Diagram from 0020e4 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0020e4 | U1 · IN | Input bypass · C19 10uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B6) |
| 0020e4 | U1 · OUT | Output bypass · C13 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0020e4&block=B6) |

## Components

MIC5205-3.3V (150mA), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [0020e4 analysis](../../../../parts/oomp_project_github_sparkfun_edison_arduino_block_arduino_block_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic520533_sparkfun_spar_0020e4`
<!-- block-examples:end -->

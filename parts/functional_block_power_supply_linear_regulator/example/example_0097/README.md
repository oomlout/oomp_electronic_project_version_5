<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 97

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_9b7230

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [WiFly Shield · 9b7230](../../../oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B6) | layout_001 | U4, C1, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9b7230 B6">](circuit.svg)

Diagram from 9b7230 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9b7230 | U4 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B6) |
| 9b7230 | U4 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9b7230&block=B6) |

## Components

3.3V, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [9b7230 analysis](../../../../parts/oomp_project_github_sparkfun_wi_fly_shield_wifly_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_9b7230`
<!-- block-examples:end -->

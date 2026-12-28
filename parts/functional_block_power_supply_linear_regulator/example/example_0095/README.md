<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 95

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_94bd53_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [LSM303 breakout board · 94bd53](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B5) | layout_001 | U3, C2, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 94bd53 B5">](circuit.svg)

Diagram from 94bd53 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 94bd53 | U3 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B5) |
| 94bd53 | U3 · OUT | Output bypass · C6 2.2uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53&block=B5) |

## Components

3.3V, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_2_2_micro_farad](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad)

First listed board · [94bd53 analysis](../../../../parts/oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_94bd53_b5`
<!-- block-examples:end -->

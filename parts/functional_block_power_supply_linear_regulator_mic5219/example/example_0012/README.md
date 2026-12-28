<!-- block-examples:start -->
# Linear regulator · MIC5219 3.3V · Example 12

[functional_block_power_supply_linear_regulator_mic5219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_d7be83

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [BC127 Breakout · d7be83](../../../oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B7) | layout_001 | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d7be83 B7">](circuit.svg)

Diagram from d7be83 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d7be83 | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B7) |
| d7be83 | U2 · OUT | Output bypass · C2 1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d7be83&block=B7) |

## Components

MIC5219 3.3V, 10uF, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [d7be83 analysis](../../../../parts/oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5219_sparkfun_spar_d7be83`
<!-- block-examples:end -->

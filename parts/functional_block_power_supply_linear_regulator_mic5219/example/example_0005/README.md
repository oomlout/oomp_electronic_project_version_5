<!-- block-examples:start -->
# Linear regulator · MIC5219 3.3V · Example 5

[functional_block_power_supply_linear_regulator_mic5219](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_63581b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Pi Block · 63581b](../../../oomp_project_github_sparkfun_edison_pi_block_pi_block_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B6) | layout_001 | U5, C4, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 63581b B6">](circuit.svg)

Diagram from 63581b · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 63581b | U5 · OUT | Output bypass · C3 10uF · 3.3V_LOCAL to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B6) |
| 63581b | U5 · OUT | Output bypass · C4 0.1uF · 3.3V_LOCAL to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=63581b&block=B6) |

## Components

MIC5219 3.3V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [63581b analysis](../../../../parts/oomp_project_github_sparkfun_edison_pi_block_pi_block_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5219_sparkfun_spar_63581b`
<!-- block-examples:end -->

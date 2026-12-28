<!-- block-examples:start -->
# Linear regulator · ADP160-3.3 · Example 3

[functional_block_power_supply_linear_regulator_adp160](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_fd0a22

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ADXL362 Wake On Shake · fd0a22](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B3) | layout_001 | U3, C4, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fd0a22 B3">](circuit.svg)

Diagram from fd0a22 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fd0a22 | U3 · VOUT | Output bypass · C3 1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B3) |
| fd0a22 | U3 · VOUT | Output bypass · C4 .1uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fd0a22&block=B3) |

## Components

ADP160-3.3, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [fd0a22 analysis](../../../../parts/oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adp160_sparkfun_spar_fd0a22`
<!-- block-examples:end -->

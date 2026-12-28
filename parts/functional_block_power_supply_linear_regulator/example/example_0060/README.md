<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 60

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_426b34

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Bluetooth Mate · 426b34](../../../oomp_project_github_sparkfun_bluetooth_mate_bluetooth_mate_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=426b34&block=B5) | layout_001 | U3, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 426b34 B5">](circuit.svg)

Diagram from 426b34 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 426b34 | U3 · IN | Input bypass · C1 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=426b34&block=B5) |
| 426b34 | U3 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=426b34&block=B5) |

## Components

V_REG_LDOSMD, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [426b34 analysis](../../../../parts/oomp_project_github_sparkfun_bluetooth_mate_bluetooth_mate_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_426b34`
<!-- block-examples:end -->

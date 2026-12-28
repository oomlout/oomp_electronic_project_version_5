<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 125

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f9d0af

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [UDB5 · f9d0af](../../../oomp_project_github_sparkfun_udb5_udb5_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f9d0af&block=B7) | layout_001 | U3, C8, C6, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f9d0af B7">](circuit.svg)

Diagram from f9d0af · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f9d0af | U3 · IN | Input bypass · C3 1uF · VCC to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f9d0af&block=B7) |
| f9d0af | U3 · OUT | Output bypass · C6 10uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f9d0af&block=B7) |
| f9d0af | U3 · OUT | Output bypass · C8 0.1uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f9d0af&block=B7) |

## Components

V_REG_LDOSMD, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [f9d0af analysis](../../../../parts/oomp_project_github_sparkfun_udb5_udb5_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_f9d0af`
<!-- block-examples:end -->

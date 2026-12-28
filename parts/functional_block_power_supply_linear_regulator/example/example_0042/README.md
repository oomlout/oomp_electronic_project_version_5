<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 42

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_15f983

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [XBee Regulated · 15f983](../../../oomp_project_github_sparkfun_xbee_explorer_regulated_xbee_regulated_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B7) | layout_001 | U3, C2, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 15f983 B7">](circuit.svg)

Diagram from 15f983 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 15f983 | U3 · IN | Input bypass · C3 10uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B7) |
| 15f983 | U3 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B7) |
| 15f983 | U3 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15f983&block=B7) |

## Components

V_REG_LDOSMD, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [15f983 analysis](../../../../parts/oomp_project_github_sparkfun_xbee_explorer_regulated_xbee_regulated_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_15f983`
<!-- block-examples:end -->

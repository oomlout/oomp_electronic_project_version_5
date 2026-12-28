<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 114

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_dcfccf

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Xbee shield · dcfccf](../../../oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcfccf&block=B8) | layout_001 | U4, C2, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dcfccf B8">](circuit.svg)

Diagram from dcfccf · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dcfccf | U4 · IN | Input bypass · C3 10uF · 5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcfccf&block=B8) |
| dcfccf | U4 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcfccf&block=B8) |
| dcfccf | U4 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dcfccf&block=B8) |

## Components

V_REG_LDOSMD, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [dcfccf analysis](../../../../parts/oomp_project_github_sparkfun_xbee_shield_xbee_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_dcfccf`
<!-- block-examples:end -->

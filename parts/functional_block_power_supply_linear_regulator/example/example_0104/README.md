<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 104

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_ba2df0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lily Pad XBee · ba2df0](../../../oomp_project_github_sparkfun_lily_pad_xbee_lily_pad_xbee_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B3) | layout_001 | U2, C4, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ba2df0 B3">](circuit.svg)

Diagram from ba2df0 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ba2df0 | U2 · IN | Input bypass · C4 1.0uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B3) |
| ba2df0 | U2 · OUT | Output bypass · C2 47uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2df0&block=B3) |

## Components

V_REG_LDOSMD, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), 47uF

First listed board · [ba2df0 analysis](../../../../parts/oomp_project_github_sparkfun_lily_pad_xbee_lily_pad_xbee_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_ba2df0`
<!-- block-examples:end -->

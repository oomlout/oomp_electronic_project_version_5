<!-- block-examples:start -->
# Environmental sensor · MPL3115A2LGA8 · Example 2

[functional_block_sensor_environmental_mpl3115a2](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_27abe3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MPL3115 A2 breakout · 27abe3](../../../oomp_project_github_sparkfun_mpl3115_a2_breakout_mpl3115_a2_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27abe3&block=B2) | layout_001 | U1, C1, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 27abe3 B2">](circuit.svg)

Diagram from 27abe3 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 27abe3 | U1 · VDD | Local bypass · C1 0.1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27abe3&block=B2) |
| 27abe3 | U1 · VDD | Local bypass · C2 10uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27abe3&block=B2) |
| 27abe3 | U1 · VDD | Local bypass · C4 1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27abe3&block=B2) |

## Components

MPL3115A2LGA8, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [27abe3 analysis](../../../../parts/oomp_project_github_sparkfun_mpl3115_a2_breakout_mpl3115_a2_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_environmental_mpl3115a2_sparkfun_spar_27abe3`
<!-- block-examples:end -->

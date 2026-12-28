<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 120

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_968dca

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [esp32 thing · 968dca](../../../oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=968dca&block=B9) | layout_001 | U3, C7, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 968dca B9">](circuit.svg)

Diagram from 968dca · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 968dca | U3 · IN | Input bypass · C7 1.0uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=968dca&block=B9) |
| 968dca | U3 · OUT | Output bypass · C10 2.2uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=968dca&block=B9) |

## Components

AP2112K-3.3V, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [968dca analysis](../../../../parts/oomp_project_github_sparkfun_esp32_thing_esp32_thing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_968dca`
<!-- block-examples:end -->

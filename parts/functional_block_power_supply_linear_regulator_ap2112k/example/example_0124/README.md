<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 124

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_a8012a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SAMD51 Thing Plus · a8012a](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8012a&block=B7) | layout_001 | U3, C7, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a8012a B7">](circuit.svg)

Diagram from a8012a · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a8012a | U3 · IN | Input bypass · C7 1.0uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8012a&block=B7) |
| a8012a | U3 · OUT | Output bypass · C10 2.2uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a8012a&block=B7) |

## Components

AP2112K-3.3V, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [a8012a analysis](../../../../parts/oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_a8012a`
<!-- block-examples:end -->

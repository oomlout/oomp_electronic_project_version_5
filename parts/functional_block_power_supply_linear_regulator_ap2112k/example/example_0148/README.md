<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 148

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e4681c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [XBEE3 Thing Plus · e4681c](../../../oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B7) | layout_001 | U3, C10, C7, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e4681c B7">](circuit.svg)

Diagram from e4681c · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e4681c | U3 · IN | Input bypass · C7 1.0uF · Net-(Q1-S) to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B7) |
| e4681c | U3 · OUT | Output bypass · C10 1.0uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B7) |
| e4681c | U3 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4681c&block=B7) |

## Components

AP2112K-3.3V, [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [e4681c analysis](../../../../parts/oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_e4681c`
<!-- block-examples:end -->

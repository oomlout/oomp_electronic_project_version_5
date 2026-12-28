<!-- block-examples:start -->
# Linear regulator · APK2112-3.3V · Example 131

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b7e900

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [GPS Shield · b7e900](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B3) | layout_001 | U1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b7e900 B3">](circuit.svg)

Diagram from b7e900 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b7e900 | U1 · IN | Input bypass · C1 1.0uF · 5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B3) |
| b7e900 | U1 · OUT | Output bypass · C2 1.0uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900&block=B3) |

## Components

APK2112-3.3V, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [b7e900 analysis](../../../../parts/oomp_project_github_sparkfun_gps_shield_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_b7e900`
<!-- block-examples:end -->

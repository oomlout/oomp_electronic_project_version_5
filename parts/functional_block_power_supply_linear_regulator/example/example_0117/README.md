<!-- block-examples:start -->
# Linear regulator · AP7361C-33FGE · Example 117

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e20525

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [lte cat m1 shield sara r4 · e20525](../../../oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20525&block=B7) | layout_001 | U5, C12, C6, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e20525 B7">](circuit.svg)

Diagram from e20525 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e20525 | U5 · IN | Input bypass · C6 4.7uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20525&block=B7) |
| e20525 | U5 · OUT | Output bypass · C12 100uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20525&block=B7) |
| e20525 | U5 · OUT | Output bypass · C7 4.7uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e20525&block=B7) |

## Components

AP7361C-33FGE, 100uF, [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [e20525 analysis](../../../../parts/oomp_project_github_sparkfun_lte_cat_m1_shield_lte_cat_m1_shield_sara_r4_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_e20525`
<!-- block-examples:end -->

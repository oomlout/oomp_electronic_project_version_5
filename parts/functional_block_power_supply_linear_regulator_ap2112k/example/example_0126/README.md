<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 126

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_ac050a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Director Board · ac050a](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac050a&block=B13) | layout_001 | U3, C10, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ac050a B13">](circuit.svg)

Diagram from ac050a · B13. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ac050a | U3 · IN | Input bypass · C8 1.0uF · V_USB to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac050a&block=B13) |
| ac050a | U3 · OUT | Output bypass · C10 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac050a&block=B13) |
| ac050a | U3 · OUT | Output bypass · C9 2.2uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac050a&block=B13) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [ac050a analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_ac050a`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 74

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_0fc0e9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Artemis Nano · 0fc0e9](../../../oomp_project_github_sparkfun_black_board_artemis_nano_artemis_nano_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fc0e9&block=B9) | layout_001 | U3, C8, C9 | proposed |
| [Red Board Artemis Nano · 3547f8](../../../oomp_project_github_sparkfun_red_board_artemis_nano_red_board_artemis_nano_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3547f8&block=B9) | layout_001 | U3, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0fc0e9 B9">](circuit.svg)

Diagram from 0fc0e9 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0fc0e9 | U3 · IN | Input bypass · C8 1.0uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fc0e9&block=B9) |
| 0fc0e9 | U3 · OUT | Output bypass · C9 1.0uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0fc0e9&block=B9) |
| 3547f8 | U3 · IN | Input bypass · C8 1.0uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3547f8&block=B9) |
| 3547f8 | U3 · OUT | Output bypass · C9 1.0uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3547f8&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [0fc0e9 analysis](../../../../parts/oomp_project_github_sparkfun_black_board_artemis_nano_artemis_nano_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_0fc0e9`
<!-- block-examples:end -->

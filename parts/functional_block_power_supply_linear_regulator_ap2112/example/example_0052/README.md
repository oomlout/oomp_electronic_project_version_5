<!-- block-examples:start -->
# Linear regulator · AP2112-3.3V · Example 52

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e175ef

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Black Board · e175ef](../../../oomp_project_github_sparkfun_black_board_black_board_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e175ef&block=B10) | layout_001 | U3, C16, C3, C6 | proposed |
| [Red Board Artemis · 738ab1](../../../oomp_project_github_sparkfun_red_board_artemis_red_board_artemis_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=738ab1&block=B8) | layout_001 | U3, C16, C3, C6 | proposed |
| [Black Board Artemis · 9ea8de](../../../oomp_project_github_sparkfun_black_board_artemis_black_board_artemis_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ea8de&block=B10) | layout_001 | U3, C16, C3, C6 | proposed |
| [Black Board Artemis ATP · 4be990](../../../oomp_project_github_sparkfun_black_board_artemis_atp_black_board_artemis_atp_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4be990&block=B10) | layout_001 | U3, C16, C3, C6 | proposed |
| [Red Board Artemis ATP · f8ee81](../../../oomp_project_github_sparkfun_red_board_artemis_atp_red_board_artemis_atp_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ee81&block=B10) | layout_001 | U3, C16, C3, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e175ef B10">](circuit.svg)

Diagram from e175ef · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e175ef | U3 · IN | Input bypass · C3 10uF · 5V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e175ef&block=B10) |
| e175ef | U3 · OUT | Output bypass · C16 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e175ef&block=B10) |
| e175ef | U3 · OUT | Output bypass · C6 10uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e175ef&block=B10) |
| 738ab1 | U3 · IN | Input bypass · C3 10uF · 5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=738ab1&block=B8) |
| 738ab1 | U3 · OUT | Output bypass · C16 1.0uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=738ab1&block=B8) |
| 738ab1 | U3 · OUT | Output bypass · C6 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=738ab1&block=B8) |
| 9ea8de | U3 · IN | Input bypass · C3 10uF · 5V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ea8de&block=B10) |
| 9ea8de | U3 · OUT | Output bypass · C16 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ea8de&block=B10) |
| 9ea8de | U3 · OUT | Output bypass · C6 10uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ea8de&block=B10) |
| 4be990 | U3 · IN | Input bypass · C3 10uF · 5V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4be990&block=B10) |
| 4be990 | U3 · OUT | Output bypass · C16 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4be990&block=B10) |
| 4be990 | U3 · OUT | Output bypass · C6 10uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4be990&block=B10) |
| f8ee81 | U3 · IN | Input bypass · C3 10uF · 5V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ee81&block=B10) |
| f8ee81 | U3 · OUT | Output bypass · C16 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ee81&block=B10) |
| f8ee81 | U3 · OUT | Output bypass · C6 10uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f8ee81&block=B10) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), 10uF, 10uF

First listed board · [e175ef analysis](../../../../parts/oomp_project_github_sparkfun_black_board_black_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_sparkfun_spar_e175ef`
<!-- block-examples:end -->

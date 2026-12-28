<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 81

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_16af89

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lumi Drive · 16af89](../../../oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16af89&block=B10) | layout_001 | U3, C10, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 16af89 B10">](circuit.svg)

Diagram from 16af89 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 16af89 | U3 · IN | Input bypass · C8 1.0uF · VIN to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16af89&block=B10) |
| 16af89 | U3 · OUT | Output bypass · C10 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16af89&block=B10) |
| 16af89 | U3 · OUT | Output bypass · C9 2.2uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=16af89&block=B10) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [16af89 analysis](../../../../parts/oomp_project_github_sparkfun_lumi_drive_lumi_drive_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_16af89`
<!-- block-examples:end -->

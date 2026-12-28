<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 102

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_70557d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [sparkfun samd21 mini breakout · 70557d](../../../oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=70557d&block=B7) | layout_001 | U2, C1, C7, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 70557d B7">](circuit.svg)

Diagram from 70557d · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 70557d | U2 · IN | Input bypass · C7 1.0uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=70557d&block=B7) |
| 70557d | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=70557d&block=B7) |
| 70557d | U2 · OUT | Output bypass · C8 2.2uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=70557d&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [70557d analysis](../../../../parts/oomp_project_github_sparkfun_samd21_mini_breakout_sparkfun_samd21_mini_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_70557d`
<!-- block-examples:end -->

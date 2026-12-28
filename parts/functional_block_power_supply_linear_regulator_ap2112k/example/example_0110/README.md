<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 110

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_82a1da

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [LCD TFT Breakout 1in8 128x160 · 82a1da](../../../oomp_project_github_sparkfun_lcd_tft_breakout_1in8_128x160_lcd_tft_breakout_1in8_128x160_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a1da&block=B4) | layout_001 | U3, C2, C5, C1, C4, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 82a1da B4">](circuit.svg)

Diagram from 82a1da · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 82a1da | U3 · IN | Input bypass · C1 1.0uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a1da&block=B4) |
| 82a1da | U3 · IN | Input bypass · C2 0.1uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a1da&block=B4) |
| 82a1da | U3 · OUT | Output bypass · C3 4.7uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a1da&block=B4) |
| 82a1da | U3 · OUT | Output bypass · C4 1.0uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a1da&block=B4) |
| 82a1da | U3 · OUT | Output bypass · C5 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82a1da&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [82a1da analysis](../../../../parts/oomp_project_github_sparkfun_lcd_tft_breakout_1in8_128x160_lcd_tft_breakout_1in8_128x160_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_82a1da`
<!-- block-examples:end -->

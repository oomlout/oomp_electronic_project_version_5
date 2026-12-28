<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 87

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_2e3b1e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [esp8266 ir blaster · 2e3b1e](../../../oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B6) | [layout_001](layout_001/README.md) | U3, C3, C4 | proposed |
| [1.81 Grayscale OLED Breakout · a1c558](../../../oomp_project_github_sparkfun_flexible_grayscale_oled_1_81_grayscale_oled_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B3) | [layout_002](layout_002/README.md) | U2, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2e3b1e B6">](circuit.svg)

Diagram from 2e3b1e · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2e3b1e | U3 · IN | Input bypass · C3 1.0uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B6) |
| 2e3b1e | U3 · OUT | Output bypass · C4 2.2uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2e3b1e&block=B6) |
| a1c558 | U2 · IN | Input bypass · C8 1.0uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B3) |
| a1c558 | U2 · OUT | Output bypass · C9 2.2uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a1c558&block=B3) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [2e3b1e analysis](../../../../parts/oomp_project_github_sparkfun_esp8266_wi_fi_ir_blaster_esp8266_ir_blaster_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_2e3b1e`
<!-- block-examples:end -->

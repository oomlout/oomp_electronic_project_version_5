<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 14

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_346bad

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit OLED 128x32 Mono I2 C STEMMA QT · 346bad](../../../oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_stemma_qt_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=346bad&block=B7) | layout_001 | U2, C2, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 346bad B7">](circuit.svg)

Diagram from 346bad · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 346bad | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=346bad&block=B7) |
| 346bad | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND (inferred, 1.87 mm) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=346bad&block=B9) |
| 346bad | U2 · OUT | Output bypass · C7 1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=346bad&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [346bad analysis](../../../../parts/oomp_project_github_adafruit_adafruit_128x32_i2_c_oled_breakout_pcb_adafruit_oled_128x32_mono_i2_c_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_346bad`
<!-- block-examples:end -->

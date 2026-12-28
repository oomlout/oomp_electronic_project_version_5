<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 119

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_94df72

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SAMD21 Pro RF · 94df72](../../../oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94df72&block=B9) | layout_001 | U6, C14, C12, C5, C13 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 94df72 B9">](circuit.svg)

Diagram from 94df72 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 94df72 | U6 · IN | Input bypass · C5 1.0uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94df72&block=B9) |
| 94df72 | U6 · OUT | Output bypass · C12 1.0uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94df72&block=B9) |
| 94df72 | U6 · OUT | Output bypass · C13 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94df72&block=B9) |
| 94df72 | U6 · OUT | Output bypass · C14 0.1uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94df72&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), 10uF

First listed board · [94df72 analysis](../../../../parts/oomp_project_github_sparkfun_samd21_pro_rf_samd21_pro_rf_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_94df72`
<!-- block-examples:end -->

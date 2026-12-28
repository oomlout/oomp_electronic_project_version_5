<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 24

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_82375b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather M4 Express · 82375b](../../../oomp_project_github_adafruit_adafruit_feather_m4_express_pcb_adafruit_feather_m4_express_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82375b&block=B6) | [layout_001](layout_001/README.md) | U2, C8 | proposed |
| [Adafruit Feather RP2040 Original · faf9a0](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_original_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=faf9a0&block=B6) | [layout_002](layout_002/README.md) | U2, C4 | proposed |
| [Adafruit Feather STM32 F405 Express · 8c696e](../../../oomp_project_github_adafruit_adafruit_feather_stm32_f405_express_pcb_adafruit_feather_stm32_f405_express_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8c696e&block=B8) | [layout_003](layout_003/README.md) | U2, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 82375b B6">](circuit.svg)

Diagram from 82375b · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 82375b | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=82375b&block=B6) |
| faf9a0 | U2 · OUT | Output bypass · C4 10µF · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=faf9a0&block=B6) |
| 8c696e | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8c696e&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [82375b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_m4_express_pcb_adafruit_feather_m4_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_82375b`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 42

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_d2c3a7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather 32u4 RFMxx · d2c3a7](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2c3a7&block=B7) | [layout_001](layout_001/README.md) | U2, C8, C7 | proposed |
| [Adafruit Feather M0 Express · 137e36](../../../oomp_project_github_adafruit_adafruit_feather_m0_express_pcb_adafruit_feather_m0_express_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=137e36&block=B7) | [layout_002](layout_002/README.md) | U2, C8, C7 | proposed |
| [Adafruit Feather Zero BLE · df88bd](../../../oomp_project_github_adafruit_adafruit_feather_m0_bluefruit_le_pcb_adafruit_feather_zero_ble_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df88bd&block=B9) | [layout_003](layout_003/README.md) | U2, C8, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d2c3a7 B7">](circuit.svg)

Diagram from d2c3a7 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d2c3a7 | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2c3a7&block=B7) |
| d2c3a7 | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2c3a7&block=B7) |
| 137e36 | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=137e36&block=B7) |
| 137e36 | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=137e36&block=B7) |
| df88bd | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df88bd&block=B9) |
| df88bd | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df88bd&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [d2c3a7 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_d2c3a7`
<!-- block-examples:end -->

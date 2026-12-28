<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 38

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_91c64b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather M0 RFMxx · 91c64b](../../../oomp_project_github_adafruit_adafruit_feather_m0_rfm_lo_ra_pcb_adafruit_feather_m0_rfmxx_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91c64b&block=B7) | [layout_001](layout_001/README.md) | U2, C8, C7 | proposed |
| [Adafruit Feather M0 Wi Fi · 48b7ab](../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=48b7ab&block=B9) | [layout_002](layout_002/README.md) | U2, C8, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 91c64b B7">](circuit.svg)

Diagram from 91c64b · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 91c64b | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91c64b&block=B7) |
| 91c64b | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91c64b&block=B7) |
| 48b7ab | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=48b7ab&block=B9) |
| 48b7ab | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=48b7ab&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [91c64b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_m0_rfm_lo_ra_pcb_adafruit_feather_m0_rfmxx_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_91c64b`
<!-- block-examples:end -->

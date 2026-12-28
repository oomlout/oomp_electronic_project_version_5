<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 23

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_4f26bd_b6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Itsy Bitsy M4 · 4f26bd](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_m4_express_pcb_adafruit_itsy_bitsy_m4_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f26bd&block=B6) | layout_001 | U2, C6, C7 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4f26bd B6">](circuit.svg)

Diagram from 4f26bd · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4f26bd | U2 · IN | Input bypass · C6 10µF · VHI to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f26bd&block=B6) |
| 4f26bd | U2 · OUT | Output bypass · C7 1uF · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f26bd&block=B6) |
| 4f26bd | U2 · OUT | Output bypass · C8 10µF · +3V3 to GND (inferred, 1.95 mm) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f26bd&block=B15) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [4f26bd analysis](../../../../parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_m4_express_pcb_adafruit_itsy_bitsy_m4_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_4f26bd_b6`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 20

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_44a5cf

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Metro M7 i MX RT1011 with Air Lift · 44a5cf](../../../oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a5cf&block=B8) | layout_001 | U2, C6, C53, C3, C44, C54 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 44a5cf B8">](circuit.svg)

Diagram from 44a5cf · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 44a5cf | U2 · IN | Input bypass · C2 10uF · +5V to GND (inferred, 3.48 mm) | [B63](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a5cf&block=B63) |
| 44a5cf | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a5cf&block=B8) |
| 44a5cf | U2 · OUT | Output bypass · C44 1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a5cf&block=B8) |
| 44a5cf | U2 · OUT | Output bypass · C53 0.22uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a5cf&block=B8) |
| 44a5cf | U2 · OUT | Output bypass · C54 1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a5cf&block=B8) |
| 44a5cf | U2 · OUT | Output bypass · C6 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=44a5cf&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [44a5cf analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_m7_with_air_lift_pcb_adafruit_metro_m7_i_mx_rt1011_with_air_lift_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_44a5cf`
<!-- block-examples:end -->

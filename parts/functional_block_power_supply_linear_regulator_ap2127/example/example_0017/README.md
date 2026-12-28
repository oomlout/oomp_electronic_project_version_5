<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 17

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8bb123

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit VL53L5CX Time-of-Flight Distance 8x8 Pixel Camera - STEMMA QT / Qwiic · 8bb123](../../../oomp_project_github_adafruit_adafruit_vl53_l5_cx_time_of_flight_pcb_adafruit_vl53_l5_cx_time_of_flight_rev_b_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb123&block=B6) | layout_001 | U3, C4 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8bb123 B6">](circuit.svg)

Diagram from 8bb123 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8bb123 | U3 · IN | Input bypass · C4 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb123&block=B6) |
| 8bb123 | U3 · OUT | Output bypass · C5 10uF · 3.3V to GND (inferred, 3.13 mm) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb123&block=B11) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [8bb123 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_vl53_l5_cx_time_of_flight_pcb_adafruit_vl53_l5_cx_time_of_flight_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_8bb123`
<!-- block-examples:end -->

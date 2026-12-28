<!-- block-examples:start -->
# Linear regulator · AP2112(3.3V) · Example 25

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_848244

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Eye Lights LED Glasses Driver · 848244](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=848244&block=B9) | layout_001 | U2, C5, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 848244 B9">](circuit.svg)

Diagram from 848244 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 848244 | U2 · IN | Input bypass · C7 10uF · VIN to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=848244&block=B9) |
| 848244 | U2 · OUT | Output bypass · C5 10uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=848244&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [848244 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_848244`
<!-- block-examples:end -->

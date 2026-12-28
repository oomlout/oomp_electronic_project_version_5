<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 2

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_35afdc

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Itsy Bitsy ESP32 · 35afdc](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B7) | layout_001 | U2, C1, C5, C7, C8, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 35afdc B7">](circuit.svg)

Diagram from 35afdc · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 35afdc | U2 · IN | Input bypass · C7 10uF · VHI to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B7) |
| 35afdc | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B7) |
| 35afdc | U2 · OUT | Output bypass · C3 1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B7) |
| 35afdc | U2 · OUT | Output bypass · C5 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B7) |
| 35afdc | U2 · OUT | Output bypass · C8 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35afdc&block=B7) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [35afdc analysis](../../../../parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_esp32_pcb_adafruit_itsy_bitsy_esp32_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_adafruit_adaf_35afdc`
<!-- block-examples:end -->

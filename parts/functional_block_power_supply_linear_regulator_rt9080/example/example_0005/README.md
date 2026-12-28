<!-- block-examples:start -->
# Linear regulator · RT9080-3.3 · Example 5

[functional_block_power_supply_linear_regulator_rt9080](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8f8b04

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Mini Sparkle Motion · 8f8b04](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f8b04&block=B8) | layout_001 | U2, C1, C11, C14 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8f8b04 B8">](circuit.svg)

Diagram from 8f8b04 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8f8b04 | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f8b04&block=B8) |
| 8f8b04 | U2 · OUT | Output bypass · C11 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f8b04&block=B8) |
| 8f8b04 | U2 · OUT | Output bypass · C14 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f8b04&block=B8) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_richtek_rt9080_33), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [8f8b04 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9080_adafruit_adaf_8f8b04`
<!-- block-examples:end -->

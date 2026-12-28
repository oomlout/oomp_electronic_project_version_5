<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 21

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_4b4266

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit KB2040 · 4b4266](../../../oomp_project_github_adafruit_adafruit_kb2040_pcb_adafruit_kb2040_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4266&block=B9) | layout_001 | U2, C6, C8, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4b4266 B9">](circuit.svg)

Diagram from 4b4266 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4b4266 | U2 · IN | Input bypass · C6 10µF · RAW to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4266&block=B9) |
| 4b4266 | U2 · OUT | Output bypass · C10 1uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4266&block=B9) |
| 4b4266 | U2 · OUT | Output bypass · C8 10µF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b4266&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [4b4266 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_kb2040_pcb_adafruit_kb2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_4b4266`
<!-- block-examples:end -->

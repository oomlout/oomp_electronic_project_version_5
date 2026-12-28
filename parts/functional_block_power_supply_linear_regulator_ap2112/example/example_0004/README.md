<!-- block-examples:start -->
# Linear regulator · AP2112-3.3 · Example 4

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_1823f8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Hallowing M4 · 1823f8](../../../oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1823f8&block=B9) | layout_001 | U6, C16, C12 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1823f8 B9">](circuit.svg)

Diagram from 1823f8 · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1823f8 | U6 · OUT | Output bypass · C12 1uF · +3V3 to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1823f8&block=B9) |
| 1823f8 | U6 · OUT | Output bypass · C16 10µF · +3V3 to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1823f8&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [1823f8 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_hallowing_m4_pcb_adafruit_hallowing_m4_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_1823f8`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 33

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_726526

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Neo Trellis M4 · 726526](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/README.md#inside-the-board) | [B38](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=726526&block=B38) | layout_001 | U1, C11, C9, C10 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 726526 B38">](circuit.svg)

Diagram from 726526 · B38. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 726526 | U1 · IN | Input bypass · C9 10µF · VDD to GND | [B38](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=726526&block=B38) |
| 726526 | U1 · OUT | Output bypass · C10 1uF · 3.3V to GND | [B38](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=726526&block=B38) |
| 726526 | U1 · OUT | Output bypass · C11 10µF · 3.3V to GND | [B38](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=726526&block=B38) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [726526 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_726526`
<!-- block-examples:end -->

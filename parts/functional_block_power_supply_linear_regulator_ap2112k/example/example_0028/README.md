<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 28

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6609c1_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit PMSA003 I · 6609c1](../../../oomp_project_github_adafruit_adafruit_pmsa003_i_pcb_adafruit_pmsa003_i_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6609c1&block=B5) | layout_001 | U2, C1, C2, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6609c1 B5">](circuit.svg)

Diagram from 6609c1 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6609c1 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6609c1&block=B5) |
| 6609c1 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6609c1&block=B5) |
| 6609c1 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6609c1&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [6609c1 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pmsa003_i_pcb_adafruit_pmsa003_i_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_6609c1_b5`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 6

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_17f708

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit LIS331 · 17f708](../../../oomp_project_github_adafruit_adafruit_lis331_pcb_adafruit_lis331_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=17f708&block=B5) | layout_001 | U2, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 17f708 B5">](circuit.svg)

Diagram from 17f708 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 17f708 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=17f708&block=B5) |
| 17f708 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND (inferred, 2.18 mm) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=17f708&block=B11) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [17f708 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_lis331_pcb_adafruit_lis331_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_17f708`
<!-- block-examples:end -->

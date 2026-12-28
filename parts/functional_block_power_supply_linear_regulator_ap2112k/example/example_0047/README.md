<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 47

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_b0b20e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Fun House · b0b20e](../../../oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0b20e&block=B9) | layout_001 | U4, C2, C5, C9, C17 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b0b20e B9">](circuit.svg)

Diagram from b0b20e · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b0b20e | U4 · OUT | Output bypass · C17 10µF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0b20e&block=B9) |
| b0b20e | U4 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0b20e&block=B9) |
| b0b20e | U4 · OUT | Output bypass · C5 0.1uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0b20e&block=B9) |
| b0b20e | U4 · OUT | Output bypass · C9 10uF/10V+ · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b0b20e&block=B9) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [b0b20e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_fun_house_pcb_adafruit_fun_house_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_b0b20e`
<!-- block-examples:end -->

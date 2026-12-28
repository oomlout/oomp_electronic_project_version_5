<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 67

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f567c0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit LSM303 AGR · f567c0](../../../oomp_project_github_adafruit_adafruit_lsm303_agr_pcb_adafruit_lsm303_agr_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f567c0&block=B5) | layout_001 | U2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f567c0 B5">](circuit.svg)

Diagram from f567c0 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f567c0 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f567c0&block=B5) |
| f567c0 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f567c0&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f567c0 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_lsm303_agr_pcb_adafruit_lsm303_agr_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_f567c0`
<!-- block-examples:end -->

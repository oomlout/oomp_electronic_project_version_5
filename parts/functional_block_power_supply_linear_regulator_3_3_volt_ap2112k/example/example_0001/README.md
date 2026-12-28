<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 1

[functional_block_power_supply_linear_regulator_3_3_volt_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_12d373

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit LIS3MDL + LSM6DS33 · 12d373](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12d373&block=B6) | layout_001 | U2, C2, C3, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 12d373 B6">](circuit.svg)

Diagram from 12d373 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 12d373 | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12d373&block=B6) |
| 12d373 | U2 · OUT | Output bypass · C1 0.1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12d373&block=B6) |
| 12d373 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12d373&block=B6) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [12d373 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_3_3_volt_ap2112k_adafruit_adaf_12d373`
<!-- block-examples:end -->

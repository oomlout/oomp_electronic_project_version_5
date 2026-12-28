<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 37

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8c38e5_b4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MLX90393 Wide Range Magnetometer · 8c38e5](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_wide_range_magnetometer_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8c38e5&block=B4) | layout_001 | U2, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8c38e5 B4">](circuit.svg)

Diagram from 8c38e5 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8c38e5 | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8c38e5&block=B4) |
| 8c38e5 | U2 · OUT | Output bypass · C1 10uf · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8c38e5&block=B4) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [8c38e5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_wide_range_magnetometer_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_8c38e5_b4`
<!-- block-examples:end -->

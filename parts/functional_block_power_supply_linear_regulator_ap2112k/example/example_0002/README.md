<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 2

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_0e03b6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit RGB Matrix Feather Wing · 0e03b6](../../../oomp_project_github_adafruit_adafruit_rgb_matrix_feather_wing_pcb_adafruit_rgb_matrix_feather_wing_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0e03b6&block=B1) | layout_001 | IC2, C6, C7, R1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0e03b6 B1">](circuit.svg)

Diagram from 0e03b6 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0e03b6 | IC2 · VIN | Input bypass · C6 10uF · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0e03b6&block=B1) |
| 0e03b6 | IC2 · VOUT | Output bypass · C7 10uF · +3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0e03b6&block=B1) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm)

First listed board · [0e03b6 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_rgb_matrix_feather_wing_pcb_adafruit_rgb_matrix_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_0e03b6`
<!-- block-examples:end -->

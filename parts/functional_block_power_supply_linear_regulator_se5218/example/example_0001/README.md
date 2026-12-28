<!-- block-examples:start -->
# Linear regulator · SE5218 · Example 1

[functional_block_power_supply_linear_regulator_se5218](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_69b36d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PIR Movement Sensor · 69b36d](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B1) | layout_001 | U2, C1, C2, JP1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 69b36d B1">](circuit.svg)

Diagram from 69b36d · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 69b36d | U2 · VIN | Input bypass · C1 2u2 · Net-(U2-EN) to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B1) |
| 69b36d | U2 · VOUT | Output bypass · C2 2u2 · 3V3 to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B1) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), SMD-JUMPER-CONNECTED_TRACE_SLODERMASK

First listed board · [69b36d analysis](../../../../parts/oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_se5218_soldered_electronics_sold_69b36d`
<!-- block-examples:end -->

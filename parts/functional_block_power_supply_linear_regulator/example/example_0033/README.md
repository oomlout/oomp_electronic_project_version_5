<!-- block-examples:start -->
# Linear regulator · SE5218ALG · Example 33

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_4b1a72

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [BMP388 Breakout · 4b1a72](../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b1a72&block=B5) | layout_001 | U3, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4b1a72 B5">](circuit.svg)

Diagram from 4b1a72 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4b1a72 | U3 · VIN | Input bypass · C3 2u2 · Net-(U3-EN) to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b1a72&block=B5) |
| 4b1a72 | U3 · VOUT | Output bypass · C4 2u2 · 3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b1a72&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218alg](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_se5218alg), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [4b1a72 analysis](../../../../parts/oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_soldered_electronics_sold_4b1a72`
<!-- block-examples:end -->

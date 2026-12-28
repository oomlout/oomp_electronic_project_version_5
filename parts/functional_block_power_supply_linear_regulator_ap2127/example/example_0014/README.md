<!-- block-examples:start -->
# Linear regulator · AP2127-3.3K · Example 14

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_72b0b1_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit SGP41 Gas Sensor Breakout · 72b0b1](../../../oomp_project_github_adafruit_adafruit_sgp41_gas_sensor_breakout_pcb_adafruit_sgp41_gas_sensor_breakout_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72b0b1&block=B5) | layout_001 | U1, C4, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 72b0b1 B5">](circuit.svg)

Diagram from 72b0b1 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 72b0b1 | U1 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72b0b1&block=B5) |
| 72b0b1 | U1 · OUT | Output bypass · C5 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72b0b1&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [72b0b1 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_sgp41_gas_sensor_breakout_pcb_adafruit_sgp41_gas_sensor_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_72b0b1_b5`
<!-- block-examples:end -->

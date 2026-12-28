<!-- block-examples:start -->
# Linear regulator · AP2127K-3.3 · Example 20

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_abc78d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit VCNL4200 Long Distance IR Sensor Breakout · abc78d](../../../oomp_project_github_adafruit_adafruit_vcnl4200_breakout_pcb_adafruit_vcnl4200_long_distance_ir_sensor_breakout_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc78d&block=B5) | layout_001 | U2, C2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on abc78d B5">](circuit.svg)

Diagram from abc78d · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| abc78d | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc78d&block=B5) |
| abc78d | U2 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc78d&block=B5) |
| abc78d | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc78d&block=B5) |

## Components

[electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_23_5_diodes_ap2127k_3_3trg1), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [abc78d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_vcnl4200_breakout_pcb_adafruit_vcnl4200_long_distance_ir_sensor_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_abc78d`
<!-- block-examples:end -->

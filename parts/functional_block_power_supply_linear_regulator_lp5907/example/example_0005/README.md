<!-- block-examples:start -->
# Linear regulator · LP5907-2.8V · Example 5

[functional_block_power_supply_linear_regulator_lp5907](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f81140

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit VL6180 Time of Flight Sensor · f81140](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_time_of_flight_sensor_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f81140&block=B5) | layout_001 | U3, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f81140 B5">](circuit.svg)

Diagram from f81140 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f81140 | U3 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f81140&block=B5) |
| f81140 | U3 · OUT | Output bypass · C5 10uF · 2.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f81140&block=B5) |

## Components

LP5907-2.8V, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f81140 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_time_of_flight_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lp5907_adafruit_adaf_f81140`
<!-- block-examples:end -->

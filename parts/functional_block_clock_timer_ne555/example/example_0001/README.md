<!-- block-examples:start -->
# Timer · NE555DR · Example 1

[functional_block_clock_timer_ne555](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_69b36d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [PIR Movement Sensor · 69b36d](../../../oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B3) | layout_001 | U3, R1, R3, C5, C4, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 69b36d B3">](circuit.svg)

Diagram from 69b36d · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 69b36d | U3 · Vcc | Local bypass · C3 100n · 5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69b36d&block=B3) |

## Components

[electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr](https://oom.lt/electronic_ic_timer_555_timer_soic_8_texas_instruments_ne555dr), TC33X-2-105E, [electronic_resistor_0603_1000_ohm](https://oom.lt/electronic_resistor_0603_1000_ohm), [electronic_capacitor_8_mm_diameter_14_5_mm_tall_electrolytic_680_micro_farad_16_volt](https://oom.lt/electronic_capacitor_8_mm_diameter_14_5_mm_tall_electrolytic_680_micro_farad_16_volt), [electronic_capacitor_0603_10_nano_farad](https://oom.lt/electronic_capacitor_0603_10_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [69b36d analysis](../../../../parts/oomp_project_github_soldered_electronics_pir_movement_sensor_board_hardware_design_sensor_pir_movement_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_clock_timer_ne555_soldered_electronics_sold_69b36d`
<!-- block-examples:end -->

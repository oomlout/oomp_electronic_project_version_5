<!-- block-examples:start -->
# Optical sensor · LTR-507ALS-01 · Example 1

[functional_block_sensor_optical_ltr507](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · soldered_electronics / sold_059356

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [LTR-507ALS Breakout · 059356](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=059356&block=B6) | layout_001 | U2, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 059356 B6">](circuit.svg)

Diagram from 059356 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 059356 | U2 · VDD | Local bypass · C1 4u7 · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=059356&block=B6) |
| 059356 | U2 · VDD | Local bypass · C2 100n · 3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=059356&block=B6) |

## Components

[electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01](https://oom.lt/electronic_sensor_light_proximity_ch_6_liteon_ltr_507als_01), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [059356 analysis](../../../../parts/oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_ltr507_soldered_electronics_sold_059356`
<!-- block-examples:end -->

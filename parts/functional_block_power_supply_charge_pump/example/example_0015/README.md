<!-- block-examples:start -->
# Charge pump · AP3602 · Example 15

[functional_block_power_supply_charge_pump](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c39d42

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit PC Joystick seesaw Breakout · c39d42](../../../oomp_project_github_adafruit_adafruit_pc_joystick_to_seesaw_pcb_adafruit_pc_joystick_seesaw_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c39d42&block=B1) | [layout_001](layout_001/README.md) | IC1, C6, C4, C2 | proposed |
| [Adafruit Neo Driver STEMMA QT · 9dd640](../../../oomp_project_github_adafruit_adafruit_neo_driver_stemma_qt_pcb_adafruit_neo_driver_stemma_qt_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9dd640&block=B1) | [layout_002](layout_002/README.md) | IC1, C6, C4, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c39d42 B1">](circuit.svg)

Diagram from c39d42 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c39d42 | IC1 · VIN | Input bypass · C4 10uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c39d42&block=B1) |
| 9dd640 | IC1 · VIN | Input bypass · C4 10uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9dd640&block=B1) |

## Components

AP3602, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [c39d42 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_pc_joystick_to_seesaw_pcb_adafruit_pc_joystick_seesaw_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_charge_pump_adafruit_adaf_c39d42`
<!-- block-examples:end -->

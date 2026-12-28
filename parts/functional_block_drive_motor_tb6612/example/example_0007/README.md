<!-- block-examples:start -->
# Motor · TB6612 SSOP · Example 7

[functional_block_drive_motor_tb6612](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8069ac

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TB6612 · 8069ac](../../../oomp_project_github_adafruit_adafruit_tb6612_motor_driver_breakout_pcb_adafruit_tb6612_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8069ac&block=B1) | layout_001 | U1, R1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8069ac B1">](circuit.svg)

Diagram from 8069ac · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8069ac | U1 · VCC | Local bypass · C2 10µF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8069ac&block=B1) |

## Components

TB6612 SSOP, [electronic_resistor_0805_10000_ohm](https://oom.lt/electronic_resistor_0805_10000_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [8069ac analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tb6612_motor_driver_breakout_pcb_adafruit_tb6612_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_drive_motor_tb6612_adafruit_adaf_8069ac`
<!-- block-examples:end -->

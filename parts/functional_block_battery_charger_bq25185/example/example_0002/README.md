<!-- block-examples:start -->
# Charger · BQ25185 · Example 2

[functional_block_battery_charger_bq25185](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6839c7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit bq25185 with 5 V Boost Breakout · 6839c7](../../../oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B1) | layout_001 | IC2, R19, R20, R1, SJ1, R16, C6, C7, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6839c7 B1">](circuit.svg)

Diagram from 6839c7 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6839c7 | IC2 · VBAT | Local bypass · C8 22uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B1) |

## Components

BQ25185, 13K, 600, 600, SOLDERJUMPER_CLOSED, [electronic_resistor_0402_10000_ohm](https://oom.lt/electronic_resistor_0402_10000_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [6839c7 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_bq25185_adafruit_adaf_6839c7`
<!-- block-examples:end -->

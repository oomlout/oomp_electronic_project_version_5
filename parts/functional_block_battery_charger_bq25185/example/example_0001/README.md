<!-- block-examples:start -->
# Charger · BQ25185 · Example 1

[functional_block_battery_charger_bq25185](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3246a5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit bq25185 Breakout · 3246a5](../../../oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3246a5&block=B1) | layout_001 | IC1, C2, C4, C3 | proposed |
| [Adafruit bq25185 Breakout1 · 917c75](../../../oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout1_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B1) | layout_001 | IC1, C2, C4, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3246a5 B1">](circuit.svg)

Diagram from 3246a5 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3246a5 | IC1 · VBAT | Local bypass · C4 22uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3246a5&block=B1) |
| 917c75 | IC1 · VBAT | Local bypass · C4 22uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=917c75&block=B1) |

## Components

BQ25185, [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [3246a5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bq25185_charger_breakout_pcb_adafruit_bq25185_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_bq25185_adafruit_adaf_3246a5`
<!-- block-examples:end -->

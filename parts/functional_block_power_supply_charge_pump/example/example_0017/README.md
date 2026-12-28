<!-- block-examples:start -->
# Charge pump · AP3602/RT9361 · Example 17

[functional_block_power_supply_charge_pump](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_df79ad

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit STEMMA QT Booster Breakout · df79ad](../../../oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df79ad&block=B1) | layout_001 | IC1, C6, C5, C4, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on df79ad B1">](circuit.svg)

Diagram from df79ad · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| df79ad | IC1 · VIN | Input bypass · C5 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=df79ad&block=B1) |

## Components

AP3602/RT9361, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [df79ad analysis](../../../../parts/oomp_project_github_adafruit_adafruit_qt_3_v_to_5_v_level_booster_pcb_adafruit_stemma_qt_booster_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_charge_pump_adafruit_adaf_df79ad`
<!-- block-examples:end -->

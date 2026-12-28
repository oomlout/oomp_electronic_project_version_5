<!-- block-examples:start -->
# Switching converter · TPS61023 · Example 2

[functional_block_power_supply_switching_converter_boost_tps61023](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6839c7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit bq25185 with 5 V Boost Breakout · 6839c7](../../../oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B2) | layout_001 | IC1, L1, R2, R3, R4, C1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6839c7 B2">](circuit.svg)

Diagram from 6839c7 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6839c7 | IC1 · VOUT | Output bypass · C1 22uF · +5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B2) |
| 6839c7 | IC1 · VOUT | Output bypass · C2 22uF · +5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B2) |
| 6839c7 | IC1 · VOUT | Output bypass · C3 22uF · +5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6839c7&block=B2) |

## Components

TPS61023, 1uH, [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm), 732K, [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [6839c7 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bq25185_with_5_v_boost_pcb_adafruit_bq25185_with_5_v_boost_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61023_adafruit_adaf_6839c7`
<!-- block-examples:end -->

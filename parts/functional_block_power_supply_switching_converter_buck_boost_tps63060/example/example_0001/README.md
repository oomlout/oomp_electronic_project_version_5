<!-- block-examples:start -->
# Switching converter · TPS63060 · Example 1

[functional_block_power_supply_switching_converter_buck_boost_tps63060](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_35dcd4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Verter TPS63060 2 A Boost Buck · 35dcd4](../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35dcd4&block=B1) | layout_001 | U1, L1, C1, C2, C3, C5, C6, C7, C8 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 35dcd4 B1">](circuit.svg)

Diagram from 35dcd4 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 35dcd4 | U1 · VIN | Input bypass · C1 10uF/16V X5R · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35dcd4&block=B1) |
| 35dcd4 | U1 · VIN | Input bypass · C2 10uF/16V X5R · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35dcd4&block=B1) |
| 35dcd4 | U1 · VOUT | Output bypass · C5 22uF/10V X5R · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35dcd4&block=B1) |
| 35dcd4 | U1 · VOUT | Output bypass · C6 22uF/10V X5R · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35dcd4&block=B1) |
| 35dcd4 | U1 · VOUT | Output bypass · C7 22uF/10V X5R · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35dcd4&block=B1) |
| 35dcd4 | U1 · VOUT | Output bypass · C8 1uF/10V X5R · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35dcd4&block=B1) |

## Components

TPS63060, NRS5030T1R0NMGJ , [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [35dcd4 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_buck_boost_tps63060_adafruit_adaf_35dcd4`
<!-- block-examples:end -->

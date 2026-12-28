<!-- block-examples:start -->
# Switching converter · LT1302 · Example 1

[functional_block_power_supply_switching_converter_boost_lt1302](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3f79f5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [mintyboostv3 · 3f79f5](../../../oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5&block=B1) | layout_001 | IC1, L1, D1, C1, C3, C4, R5, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3f79f5 B1">](circuit.svg)

Diagram from 3f79f5 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3f79f5 | IC1 · VIN | Input bypass · C1 0.1uF · BATT+ to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5&block=B1) |
| 3f79f5 | IC1 · VIN | Input bypass · C3 220uF · BATT+ to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f79f5&block=B1) |

## Components

LT1302, L, 1N5817, 0.1uF, 220uF, 220uF, 3.3k, 0.1uF

First listed board · [3f79f5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_minty_boost_pcb_mintyboostv3_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_lt1302_adafruit_adaf_3f79f5`
<!-- block-examples:end -->

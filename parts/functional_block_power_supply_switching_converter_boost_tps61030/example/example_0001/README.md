<!-- block-examples:start -->
# Switching converter · TPS61030RSAR · Example 1

[functional_block_power_supply_switching_converter_boost_tps61030](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_9ee84d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Power Boost 1000 Basic · 9ee84d](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ee84d&block=B1) | layout_001 | U1, L1, C1, C4, C2, C3, C6 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9ee84d B1">](circuit.svg)

Diagram from 9ee84d · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9ee84d | U1 · VBAT | Local bypass · C1 10uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ee84d&block=B1) |
| 9ee84d | U1 · VBAT | Local bypass · C4 0.1uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ee84d&block=B1) |
| 9ee84d | U1 · VOUT | Output bypass · C2 2.2uF · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ee84d&block=B1) |
| 9ee84d | U1 · VOUT | Output bypass · C3 100uF · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ee84d&block=B1) |
| 9ee84d | U1 · VOUT | Output bypass · C6 100uF · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ee84d&block=B1) |

## Components

TPS61030RSAR, 6.8uH, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_2_2_micro_farad](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad), 100uF, 100uF

First listed board · [9ee84d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61030_adafruit_adaf_9ee84d`
<!-- block-examples:end -->

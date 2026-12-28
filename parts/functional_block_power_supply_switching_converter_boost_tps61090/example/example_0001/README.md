<!-- block-examples:start -->
# Switching converter · TPS61090RSAR · Example 1

[functional_block_power_supply_switching_converter_boost_tps61090](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a88429

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Power Boost 500 Basic · a88429](../../../oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B1) | layout_001 | U1, L1, C1, C4, C2, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a88429 B1">](circuit.svg)

Diagram from a88429 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a88429 | U1 · VBAT | Local bypass · C1 10uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B1) |
| a88429 | U1 · VBAT | Local bypass · C4 0.1uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B1) |
| a88429 | U1 · VOUT | Output bypass · C2 2.2uF · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B1) |
| a88429 | U1 · VOUT | Output bypass · C5 100uF/6V · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88429&block=B1) |

## Components

TPS61090RSAR, VLC5045-6.8uH, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_2_2_micro_farad](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad), 100uF/6V

First listed board · [a88429 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_power_boost_500_basic_pcb_adafruit_power_boost_500_basic_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61090_adafruit_adaf_a88429`
<!-- block-examples:end -->

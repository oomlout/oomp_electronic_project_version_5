<!-- block-examples:start -->
# Switching converter · TPS61200 · Example 2

[functional_block_power_supply_switching_converter_boost_tps61200](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_69fea7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Li Power Boost Converter · 69fea7](../../../oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69fea7&block=B1) | layout_001 | U1, L1, C1, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 69fea7 B1">](circuit.svg)

Diagram from 69fea7 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 69fea7 | U1 · VIN | Input bypass · C1 10uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69fea7&block=B1) |
| 69fea7 | U1 · VOUT | Output bypass · C3 22uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=69fea7&block=B1) |

## Components

TPS61200, 4.7uH, 1.2A, [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [69fea7 analysis](../../../../parts/oomp_project_github_sparkfun_li_power_boost_converter_li_power_boost_converter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61200_sparkfun_spar_69fea7`
<!-- block-examples:end -->

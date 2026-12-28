<!-- block-examples:start -->
# Switching converter · TPS61200 · Example 1

[functional_block_power_supply_switching_converter_boost_tps61200](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_5c63b8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Single Supply Logic Level Converter · 5c63b8](../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B1) | layout_001 | U2, L1, C6, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5c63b8 B1">](circuit.svg)

Diagram from 5c63b8 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5c63b8 | U2 · VIN | Input bypass · C6 10uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B1) |
| 5c63b8 | U2 · VOUT | Output bypass · C3 22uF · 5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8&block=B1) |

## Components

TPS61200, 2.2µH/±20%/1.5A, [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [5c63b8 analysis](../../../../parts/oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61200_sparkfun_spar_5c63b8`
<!-- block-examples:end -->

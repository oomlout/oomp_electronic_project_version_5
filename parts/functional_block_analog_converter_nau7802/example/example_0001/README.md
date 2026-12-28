<!-- block-examples:start -->
# Converter · NAU7802 · Example 1

[functional_block_analog_converter_nau7802](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8afcd2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit NAU7802 Breakout · 8afcd2](../../../oomp_project_github_adafruit_adafruit_nau7802_pcb_adafruit_nau7802_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8afcd2&block=B1) | layout_001 | IC1, C2, C4, C5, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8afcd2 B1">](circuit.svg)

Diagram from 8afcd2 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8afcd2 | IC1 · AVDD | Local bypass · C4 0.1uF · AVDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8afcd2&block=B1) |
| 8afcd2 | IC1 · AVDD | Local bypass · C5 1uF · AVDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8afcd2&block=B1) |

## Components

NAU7802, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_470_pico_farad](https://oom.lt/electronic_capacitor_0603_470_pico_farad)

First listed board · [8afcd2 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_nau7802_pcb_adafruit_nau7802_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_converter_nau7802_adafruit_adaf_8afcd2`
<!-- block-examples:end -->

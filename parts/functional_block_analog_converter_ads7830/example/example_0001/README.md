<!-- block-examples:start -->
# Converter · ADC_ADS7830 · Example 1

[functional_block_analog_converter_ads7830](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_0ad2ba

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ADS7830 Breakout PCB · 0ad2ba](../../../oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B1) | layout_001 | IC1, R2, C1, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0ad2ba B1">](circuit.svg)

Diagram from 0ad2ba · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0ad2ba | IC1 · VDD | Local bypass · C3 1uF · AVDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B1) |
| 0ad2ba | IC1 · VDD | Local bypass · C4 10uF · AVDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0ad2ba&block=B1) |

## Components

ADC_ADS7830, 5ohm, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [0ad2ba analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ads7830_pcb_adafruit_ads7830_breakout_pcb_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_converter_ads7830_adafruit_adaf_0ad2ba`
<!-- block-examples:end -->

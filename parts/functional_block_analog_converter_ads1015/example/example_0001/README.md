<!-- block-examples:start -->
# Converter · ADS1015IDGST · Example 1

[functional_block_analog_converter_ads1015](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_04b716

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ADS1015 ADC STEMMA QT · 04b716](../../../oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1015_adc_stemma_qt_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04b716&block=B1) | layout_001 | U1, C1, C5, FB3, FB4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 04b716 B1">](circuit.svg)

Diagram from 04b716 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 04b716 | U1 · VDD | Local bypass · C1 10µF · AVDD to AGND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04b716&block=B1) |
| 04b716 | U1 · VDD | Local bypass · C5 0.1uF · AVDD to AGND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04b716&block=B1) |

## Components

ADS1015IDGST, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), FERRITE, FERRITE

First listed board · [04b716 analysis](../../../../parts/oomp_project_github_adafruit_ads1_x15_breakout_board_pcbs_adafruit_ads1015_adc_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_converter_ads1015_adafruit_adaf_04b716`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Thermocouple sensor · MAX31856 · Example 1

[functional_block_sensor_thermocouple_max31856](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_90b439

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MAX31856 · 90b439](../../../oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B1) | layout_001 | U2, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 90b439 B1">](circuit.svg)

Diagram from 90b439 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 90b439 | U2 · DVDD | Local bypass · C4 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B1) |
| 90b439 | U2 · AVDD | Local bypass · C5 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B1) |

## Components

[electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856](https://oom.lt/electronic_ic_converter_thermocouple_to_digital_converter_tssop_14_maxim_max31856), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad)

First listed board · [90b439 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_thermocouple_max31856_adafruit_adaf_90b439`
<!-- block-examples:end -->

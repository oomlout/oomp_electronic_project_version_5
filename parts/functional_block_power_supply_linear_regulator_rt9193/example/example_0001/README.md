<!-- block-examples:start -->
# Linear regulator · RT9193 · Example 1

[functional_block_power_supply_linear_regulator_rt9193](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_345eb1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit ADXL377 · 345eb1](../../../oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl377_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=345eb1&block=B2) | layout_001 | U2, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 345eb1 B2">](circuit.svg)

Diagram from 345eb1 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 345eb1 | U2 · IN | Input bypass · C5 10µF · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=345eb1&block=B2) |
| 345eb1 | U2 · OUT | Output bypass · C4 10µF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=345eb1&block=B2) |

## Components

RT9193, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [345eb1 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_analog_accelerometers_pcbs_adafruit_adxl377_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9193_adafruit_adaf_345eb1`
<!-- block-examples:end -->

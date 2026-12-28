<!-- block-examples:start -->
# Linear regulator · mic5225-3.3 · Example 16

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_90b439

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MAX31856 · 90b439](../../../oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B4) | layout_001 | U1, C6, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 90b439 B4">](circuit.svg)

Diagram from 90b439 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 90b439 | U1 · IN | Input bypass · C6 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B4) |
| 90b439 | U1 · OUT | Output bypass · C7 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90b439&block=B4) |

## Components

mic5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [90b439 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_max31856_pcb_adafruit_max31856_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_90b439`
<!-- block-examples:end -->

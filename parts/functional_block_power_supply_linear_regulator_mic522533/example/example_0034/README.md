<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 34

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f4dbc1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [AS726x Spectral · f4dbc1](../../../oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B4) | layout_001 | U3, C4, C1, C3 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f4dbc1 B4">](circuit.svg)

Diagram from f4dbc1 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f4dbc1 | U3 · IN | Input bypass · C3 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B4) |
| f4dbc1 | U3 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B4) |
| f4dbc1 | U3 · OUT | Output bypass · C4 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f4dbc1&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f4dbc1 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_f4dbc1`
<!-- block-examples:end -->

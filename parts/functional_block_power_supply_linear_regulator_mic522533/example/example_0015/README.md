<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 15

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_8d7372_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Si7021 Original · 8d7372](../../../oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_original_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d7372&block=B3) | [layout_001](layout_001/README.md) | U1, C2, C3 | proposed |
| [Adafruit MMA8451 · e23dff](../../../oomp_project_github_adafruit_adafruit_mma8451_breakout_pcb_adafruit_mma8451_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e23dff&block=B3) | [layout_002](layout_002/README.md) | U2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8d7372 B3">](circuit.svg)

Diagram from 8d7372 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8d7372 | U1 · IN | Input bypass · C2 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d7372&block=B3) |
| 8d7372 | U1 · OUT | Output bypass · C3 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d7372&block=B3) |
| e23dff | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e23dff&block=B3) |
| e23dff | U2 · OUT | Output bypass · C3 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e23dff&block=B3) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [8d7372 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_original_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_8d7372_b3`
<!-- block-examples:end -->

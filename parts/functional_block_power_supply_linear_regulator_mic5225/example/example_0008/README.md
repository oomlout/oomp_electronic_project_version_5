<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 8

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_2a641e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit STMPE610 · 2a641e](../../../oomp_project_github_adafruit_adafruit_stmpe610_breakout_pcb_adafruit_stmpe610_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B4) | layout_001 | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 2a641e B4">](circuit.svg)

Diagram from 2a641e · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 2a641e | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B4) |
| 2a641e | U2 · OUT | Output bypass · C1 0.1uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2a641e&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [2a641e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_stmpe610_breakout_pcb_adafruit_stmpe610_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_2a641e`
<!-- block-examples:end -->

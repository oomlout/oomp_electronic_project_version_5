<!-- block-examples:start -->
# Linear regulator · mic5225-3.3 · Example 8

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3e8013

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [AMG8833 · 3e8013](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_amg8833_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e8013&block=B4) | layout_001 | U2, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3e8013 B4">](circuit.svg)

Diagram from 3e8013 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3e8013 | U2 · IN | Input bypass · C5 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e8013&block=B4) |
| 3e8013 | U2 · OUT | Output bypass · C4 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e8013&block=B4) |

## Components

mic5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [3e8013 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_amg8833_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_3e8013`
<!-- block-examples:end -->

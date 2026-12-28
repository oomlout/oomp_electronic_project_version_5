<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 23

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_b32588

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MAX9744 · b32588](../../../oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B11) | layout_001 | U2, C2, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b32588 B11">](circuit.svg)

Diagram from b32588 · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b32588 | U2 · IN | Input bypass · C2 10µF · VDD to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B11) |
| b32588 | U2 · OUT | Output bypass · C4 10µF · 3.3V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b32588&block=B11) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [b32588 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_max9744_amplifier_pcb_adafruit_max9744_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_b32588`
<!-- block-examples:end -->

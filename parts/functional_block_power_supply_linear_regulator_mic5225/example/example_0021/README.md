<!-- block-examples:start -->
# Linear regulator · MIC5225-3 · Example 21

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ac2a45

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit CAP1188 · ac2a45](../../../oomp_project_github_adafruit_adafruit_cap1188_pcb_adafruit_cap1188_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B4) | layout_001 | U2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ac2a45 B4">](circuit.svg)

Diagram from ac2a45 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ac2a45 | U2 · IN | Input bypass · C2 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B4) |
| ac2a45 | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac2a45&block=B4) |

## Components

MIC5225-3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [ac2a45 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_cap1188_pcb_adafruit_cap1188_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_ac2a45`
<!-- block-examples:end -->

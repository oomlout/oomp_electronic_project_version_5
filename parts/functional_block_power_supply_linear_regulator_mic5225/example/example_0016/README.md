<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 16

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_6d2494

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MPL3115 A2 · 6d2494](../../../oomp_project_github_adafruit_adafruit_mpl3115_a2_pcb_mpl3115_a2_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2494&block=B4) | layout_001 | U2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6d2494 B4">](circuit.svg)

Diagram from 6d2494 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6d2494 | U2 · IN | Input bypass · C3 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2494&block=B4) |
| 6d2494 | U2 · OUT | Output bypass · C4 10uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6d2494&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [6d2494 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mpl3115_a2_pcb_mpl3115_a2_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_6d2494`
<!-- block-examples:end -->

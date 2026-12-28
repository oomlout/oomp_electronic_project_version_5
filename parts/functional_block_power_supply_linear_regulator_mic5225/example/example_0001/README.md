<!-- block-examples:start -->
# Linear regulator · MIC5225 · Example 1

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_021764

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Bluefruit EZ Key · 021764](../../../oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=021764&block=B3) | layout_001 | U2, C1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 021764 B3">](circuit.svg)

Diagram from 021764 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 021764 | U2 · IN | Input bypass · C4 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=021764&block=B3) |
| 021764 | U2 · OUT | Output bypass · C1 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=021764&block=B3) |

## Components

MIC5225, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [021764 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bluefruit_ez_key_pcb_adafruit_bluefruit_ez_key_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_021764`
<!-- block-examples:end -->

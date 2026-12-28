<!-- block-examples:start -->
# Linear regulator · MIC5225-5.0 · Example 1

[functional_block_power_supply_linear_regulator_mic522550](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_0bd6e5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Itsy Bitsy 32u4 5 V · 0bd6e5](../../../oomp_project_github_adafruit_adafruit_itsy_bitsy_32u4_pcb_itsy_bitsy_32u4_5_v_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0bd6e5&block=B3) | layout_001 | U2, C6, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0bd6e5 B3">](circuit.svg)

Diagram from 0bd6e5 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0bd6e5 | U2 · IN | Input bypass · C6 10µF · VBAT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0bd6e5&block=B3) |
| 0bd6e5 | U2 · OUT | Output bypass · C8 10µF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0bd6e5&block=B3) |

## Components

MIC5225-5.0, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [0bd6e5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_itsy_bitsy_32u4_pcb_itsy_bitsy_32u4_5_v_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522550_adafruit_adaf_0bd6e5`
<!-- block-examples:end -->

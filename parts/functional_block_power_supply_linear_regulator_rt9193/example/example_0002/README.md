<!-- block-examples:start -->
# Linear regulator · RT9193-33GB · Example 2

[functional_block_power_supply_linear_regulator_rt9193](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_4db339_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit BMP085 · 4db339](../../../oomp_project_github_adafruit_adafruit_bmp085_pcb_adafruit_bmp085_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4db339&block=B3) | layout_001 | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4db339 B3">](circuit.svg)

Diagram from 4db339 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4db339 | U2 · IN | Input bypass · C2 1.0uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4db339&block=B3) |
| 4db339 | U2 · OUT | Output bypass · C1 1.0uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4db339&block=B3) |

## Components

RT9193-33GB, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad)

First listed board · [4db339 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_bmp085_pcb_adafruit_bmp085_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9193_adafruit_adaf_4db339_b3`
<!-- block-examples:end -->

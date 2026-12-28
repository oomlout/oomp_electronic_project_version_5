<!-- block-examples:start -->
# Linear regulator · AP2112K · Example 4

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_14b339

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ATSAMD09 D14 Breakout · 14b339](../../../oomp_project_github_adafruit_adafruit_samd09_breakout_pcb_atsamd09_d14_breakout_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B4) | layout_001 | U1, C2, C1, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 14b339 B4">](circuit.svg)

Diagram from 14b339 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 14b339 | U1 · IN | Input bypass · C4 10uF · +5V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B4) |
| 14b339 | U1 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B4) |
| 14b339 | U1 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14b339&block=B4) |

## Components

AP2112K, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [14b339 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_samd09_breakout_pcb_atsamd09_d14_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_adafruit_adaf_14b339`
<!-- block-examples:end -->

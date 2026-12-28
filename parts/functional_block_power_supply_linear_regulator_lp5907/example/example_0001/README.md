<!-- block-examples:start -->
# Linear regulator · LP5907-2.8 · Example 1

[functional_block_power_supply_linear_regulator_lp5907](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_188ece

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit VL530 X STEMMA QT · 188ece](../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl530_x_stemma_qt_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=188ece&block=B5) | layout_001 | U3, C4, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 188ece B5">](circuit.svg)

Diagram from 188ece · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 188ece | U3 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=188ece&block=B5) |
| 188ece | U3 · OUT | Output bypass · C5 10uF · 2.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=188ece&block=B5) |

## Components

LP5907-2.8, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [188ece analysis](../../../../parts/oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl530_x_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lp5907_adafruit_adaf_188ece`
<!-- block-examples:end -->

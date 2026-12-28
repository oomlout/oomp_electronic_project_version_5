<!-- block-examples:start -->
# Linear regulator · LP5907-2.8 · Example 4

[functional_block_power_supply_linear_regulator_lp5907](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_dbf220

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit VL53 L1 X · dbf220](../../../oomp_project_github_adafruit_adafruit_vl53_l1_x_pcb_adafruit_vl53_l1_x_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbf220&block=B5) | layout_001 | U3, C4, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on dbf220 B5">](circuit.svg)

Diagram from dbf220 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| dbf220 | U3 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbf220&block=B5) |
| dbf220 | U3 · OUT | Output bypass · C5 10uF · 2.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dbf220&block=B5) |

## Components

LP5907-2.8, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [dbf220 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_vl53_l1_x_pcb_adafruit_vl53_l1_x_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lp5907_adafruit_adaf_dbf220`
<!-- block-examples:end -->

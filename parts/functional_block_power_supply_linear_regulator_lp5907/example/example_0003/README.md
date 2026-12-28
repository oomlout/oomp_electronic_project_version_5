<!-- block-examples:start -->
# Linear regulator · LP5907-2.8 · Example 3

[functional_block_power_supply_linear_regulator_lp5907](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_98841a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit VL53 L4 CX · 98841a](../../../oomp_project_github_adafruit_adafruit_vl53_l4_cx_pcb_adafruit_vl53_l4_cx_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=98841a&block=B5) | layout_001 | U3, C4, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 98841a B5">](circuit.svg)

Diagram from 98841a · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 98841a | U3 · IN | Input bypass · C4 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=98841a&block=B5) |
| 98841a | U3 · OUT | Output bypass · C5 10uF · 2.8V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=98841a&block=B5) |

## Components

LP5907-2.8, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [98841a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_vl53_l4_cx_pcb_adafruit_vl53_l4_cx_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lp5907_adafruit_adaf_98841a`
<!-- block-examples:end -->

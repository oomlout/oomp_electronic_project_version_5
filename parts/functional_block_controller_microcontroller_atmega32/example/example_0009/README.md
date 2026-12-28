<!-- block-examples:start -->
# Microcontroller · 32U4 · Example 9

[functional_block_controller_microcontroller_atmega32](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_9e3c8c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Pro Micro · 9e3c8c](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e3c8c&block=B9) | layout_001 | U3, C3, C10, C5, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 9e3c8c B9">](circuit.svg)

Diagram from 9e3c8c · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 9e3c8c | U3 · VCC | Local bypass · C10 1.0uF · VCC to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e3c8c&block=B9) |
| 9e3c8c | U3 · AVCC | Local bypass · C3 0.1uF · VCC to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9e3c8c&block=B9) |

## Components

32U4, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [9e3c8c analysis](../../../../parts/oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega32_sparkfun_spar_9e3c8c`
<!-- block-examples:end -->

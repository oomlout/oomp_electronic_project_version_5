<!-- block-examples:start -->
# Microcontroller · STM32F405RGT6 · Example 1

[functional_block_controller_microcontroller_stm32f405rgt6](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_6411bb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun STM32 Thing Plus · 6411bb](../../../oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb&block=B9) | layout_001 | U4, C10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6411bb B9">](circuit.svg)

Diagram from 6411bb · B9. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6411bb | U4 · VDDA | Local bypass · C10 4.7uF · 3.3V to GND | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb&block=B9) |
| 6411bb | U4 · VDDA | Local bypass · C11 0.1uF · 3.3V to GND (inferred, 2.98 mm) | [B30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb&block=B30) |
| 6411bb | U4 · VDD2 | Local bypass · C12 0.1uF · 3.3V to GND (inferred, 2.49 mm) | [B31](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb&block=B31) |
| 6411bb | U4 · VDD4 | Local bypass · C14 0.1uF · 3.3V to GND (inferred, 1.24 mm) | [B33](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6411bb&block=B33) |

## Components

STM32F405RGT6, [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad)

First listed board · [6411bb analysis](../../../../parts/oomp_project_github_sparkfun_stm32_thing_plus_spark_fun_stm32_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_stm32f405rgt6_sparkfun_spar_6411bb`
<!-- block-examples:end -->

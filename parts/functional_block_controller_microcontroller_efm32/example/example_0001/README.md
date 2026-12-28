<!-- block-examples:start -->
# Microcontroller · EFM32GG12B410F1024GL120 · Example 1

[functional_block_controller_microcontroller_efm32](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c84430

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Thing Plus MGM240 P · c84430](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c84430&block=B8) | layout_001 | U3, C18, C19, C20, C21, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c84430 B8">](circuit.svg)

Diagram from c84430 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c84430 | U3 · DVDD | Local bypass · C18 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c84430&block=B8) |
| c84430 | U3 · DVDD | Local bypass · C19 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c84430&block=B8) |
| c84430 | U3 · DVDD | Local bypass · C20 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c84430&block=B8) |
| c84430 | U3 · DVDD | Local bypass · C21 0.1uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c84430&block=B8) |
| c84430 | U3 · DVDD | Local bypass · C6 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c84430&block=B8) |

## Components

EFM32GG12B410F1024GL120, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad)

First listed board · [c84430 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_efm32_sparkfun_spar_c84430`
<!-- block-examples:end -->

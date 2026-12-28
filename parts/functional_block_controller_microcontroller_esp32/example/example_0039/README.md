<!-- block-examples:start -->
# Microcontroller · ESP32 · Example 39

[functional_block_controller_microcontroller_esp32](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_14e1bf_b5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Micro Mod ESP32 · 14e1bf](../../../oomp_project_github_sparkfun_micro_mod_esp32_processor_spark_fun_micro_mod_esp32_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14e1bf&block=B5) | layout_001 | U2, C21, C25, C18, C22 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 14e1bf B5">](circuit.svg)

Diagram from 14e1bf · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 14e1bf | U2 · VDDA | Local bypass · C18 100pF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14e1bf&block=B5) |
| 14e1bf | U2 · VDDA | Local bypass · C21 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14e1bf&block=B5) |
| 14e1bf | U2 · VDDA | Local bypass · C22 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14e1bf&block=B5) |
| 14e1bf | U2 · VDDA | Local bypass · C25 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14e1bf&block=B5) |

## Components

ESP32, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_pico_farad](https://oom.lt/electronic_capacitor_0402_100_pico_farad), [electronic_capacitor_0402_10_micro_farad](https://oom.lt/electronic_capacitor_0402_10_micro_farad)

First listed board · [14e1bf analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_esp32_processor_spark_fun_micro_mod_esp32_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_esp32_sparkfun_spar_14e1bf_b5`
<!-- block-examples:end -->

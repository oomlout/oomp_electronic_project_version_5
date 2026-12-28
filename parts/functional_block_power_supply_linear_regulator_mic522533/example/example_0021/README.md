<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 21

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ab207e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Metro Mini · ab207e](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B4) | layout_001 | U4, C8, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ab207e B4">](circuit.svg)

Diagram from ab207e · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ab207e | U4 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B4) |
| ab207e | U4 · OUT | Output bypass · C8 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab207e&block=B4) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [ab207e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_mini_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_ab207e`
<!-- block-examples:end -->

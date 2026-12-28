<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 17

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_a7e35e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Matrix Portal M4 · a7e35e](../../../oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7e35e&block=B8) | layout_001 | U2, C11, C2, C3, PC2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on a7e35e B8">](circuit.svg)

Diagram from a7e35e · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| a7e35e | U2 · IN | Input bypass · C2 10uF · +5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7e35e&block=B8) |
| a7e35e | U2 · OUT | Output bypass · C11 .1u · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7e35e&block=B8) |
| a7e35e | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a7e35e&block=B8) |

## Components

AP2112K-3.3, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), 47uF+/6.3V+

First listed board · [a7e35e analysis](../../../../parts/oomp_project_github_adafruit_adafruit_matrix_portal_m4_pcb_adafruit_matrix_portal_m4_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_a7e35e`
<!-- block-examples:end -->

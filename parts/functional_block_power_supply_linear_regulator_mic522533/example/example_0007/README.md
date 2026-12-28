<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 7

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3a104c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Metro THM+LDO · 3a104c](../../../oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a104c&block=B7) | layout_001 | U2, C13, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3a104c B7">](circuit.svg)

Diagram from 3a104c · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3a104c | U2 · IN | Input bypass · C2 0.1uF · +5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a104c&block=B7) |
| 3a104c | U2 · OUT | Output bypass · C13 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a104c&block=B7) |
| 3a104c | U2 · OUT | Output bypass · C3 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3a104c&block=B7) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [3a104c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_metro_328_pcb_metro_thm_ldo_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_3a104c`
<!-- block-examples:end -->

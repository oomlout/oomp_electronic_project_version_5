<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3 · Example 5

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_1eab69

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Fruit Jam · 1eab69](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B12) | layout_001 | U2, C18, C23, C5, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1eab69 B12">](circuit.svg)

Diagram from 1eab69 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1eab69 | U2 · IN | Input bypass · C5 10uF · 5.0V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B12) |
| 1eab69 | U2 · OUT | Output bypass · C18 10uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B12) |
| 1eab69 | U2 · OUT | Output bypass · C2 1uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B12) |
| 1eab69 | U2 · OUT | Output bypass · C23 10uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B12) |

## Components

AP2112K-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [1eab69 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_1eab69`
<!-- block-examples:end -->

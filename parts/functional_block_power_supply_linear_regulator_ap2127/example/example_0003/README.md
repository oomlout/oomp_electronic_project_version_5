<!-- block-examples:start -->
# Linear regulator · AP2127K-1.8 · Example 3

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_1eab69

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Fruit Jam · 1eab69](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B13) | layout_001 | U5, C34, C37, C44, C45 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1eab69 B13">](circuit.svg)

Diagram from 1eab69 · B13. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1eab69 | U5 · IN | Input bypass · C44 10uF · 5.0V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B13) |
| 1eab69 | U5 · OUT | Output bypass · C34 0.1uF · 1.8V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B13) |
| 1eab69 | U5 · OUT | Output bypass · C37 0.1uF · 1.8V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B13) |
| 1eab69 | U5 · OUT | Output bypass · C45 10uF · 1.8V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1eab69&block=B13) |

## Components

AP2127K-1.8, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [1eab69 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_adafruit_adaf_1eab69`
<!-- block-examples:end -->

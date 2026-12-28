<!-- block-examples:start -->
# Switching converter · TPS63070 · Example 1

[functional_block_power_supply_switching_converter_buck_boost_tps63070](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_5d778d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [gator bit · 5d778d](../../../oomp_project_github_sparkfun_gator_bit_gator_bit_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2) | layout_001 | U1, L1, R1, R2, R3, R4, C8, C9, C10, C13, C14, C15, C16 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5d778d B2">](circuit.svg)

Diagram from 5d778d · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5d778d | U1 · VIN | Input bypass · C10 10uF · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2) |
| 5d778d | U1 · VIN | Input bypass · C13 10uF · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2) |
| 5d778d | U1 · VIN | Input bypass · C14 10uF · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2) |
| 5d778d | U1 · VOUT | Output bypass · C15 22uF · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2) |
| 5d778d | U1 · VOUT | Output bypass · C16 22uF · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2) |
| 5d778d | U1 · VOUT | Output bypass · C9 22uF · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5d778d&block=B2) |

## Components

TPS63070, 1.5uH, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), 10.2K, 523k, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [5d778d analysis](../../../../parts/oomp_project_github_sparkfun_gator_bit_gator_bit_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_buck_boost_tps63070_sparkfun_spar_5d778d`
<!-- block-examples:end -->

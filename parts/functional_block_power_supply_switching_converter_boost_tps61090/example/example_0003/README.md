<!-- block-examples:start -->
# Switching converter · TPS61090RSAR · Example 3

[functional_block_power_supply_switching_converter_boost_tps61090](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_c4fbf5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Power Boost 1000 C · c4fbf5](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4fbf5&block=B1) | layout_001 | U1, L1, C1, C4, C2, C6 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c4fbf5 B1">](circuit.svg)

Diagram from c4fbf5 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c4fbf5 | U1 · VBAT | Local bypass · C1 10uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4fbf5&block=B1) |
| c4fbf5 | U1 · VBAT | Local bypass · C4 0.1uF · VBAT to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4fbf5&block=B1) |
| c4fbf5 | U1 · VOUT | Output bypass · C2 2.2uF · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4fbf5&block=B1) |
| c4fbf5 | U1 · VOUT | Output bypass · C6 100uF · 5.0V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4fbf5&block=B1) |

## Components

TPS61090RSAR, 6.8uH, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_2_2_micro_farad](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad), 100uF

First listed board · [c4fbf5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61090_adafruit_adaf_c4fbf5`
<!-- block-examples:end -->

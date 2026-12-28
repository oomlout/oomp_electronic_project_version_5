<!-- block-examples:start -->
# Switching converter · TPS61023 · Example 3

[functional_block_power_supply_switching_converter_boost_tps61023](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_ce0a69

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TPS61023 · ce0a69](../../../oomp_project_github_adafruit_adafruit_tps61023_pcb_adafruit_tps61023_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce0a69&block=B1) | layout_001 | IC1, L1, C2, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ce0a69 B1">](circuit.svg)

Diagram from ce0a69 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ce0a69 | IC1 · VIN | Input bypass · C2 22uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce0a69&block=B1) |
| ce0a69 | IC1 · VOUT | Output bypass · C1 22uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce0a69&block=B1) |
| ce0a69 | IC1 · VOUT | Output bypass · C3 22uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ce0a69&block=B1) |

## Components

TPS61023, 1uH, [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad)

First listed board · [ce0a69 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tps61023_pcb_adafruit_tps61023_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61023_adafruit_adaf_ce0a69`
<!-- block-examples:end -->

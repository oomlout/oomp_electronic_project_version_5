<!-- block-examples:start -->
# Switching converter · TPS61040 · Example 1

[functional_block_power_supply_switching_converter_boost_tps61040](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7f8f78

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit GP8403 Breakout Board · 7f8f78](../../../oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f8f78&block=B2) | layout_001 | U3, L1, D2, C1, C2, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7f8f78 B2">](circuit.svg)

Diagram from 7f8f78 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7f8f78 | U3 · VIN | Input bypass · C1 0.1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f8f78&block=B2) |
| 7f8f78 | U3 · VIN | Input bypass · C2 10uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7f8f78&block=B2) |

## Components

TPS61040, 10uH, MBR0540, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [7f8f78 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_gp8403_breakout_board_pcb_adafruit_gp8403_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61040_adafruit_adaf_7f8f78`
<!-- block-examples:end -->

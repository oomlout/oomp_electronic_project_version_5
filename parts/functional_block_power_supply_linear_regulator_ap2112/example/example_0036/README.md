<!-- block-examples:start -->
# Linear regulator · AP2112 · Example 36

[functional_block_power_supply_linear_regulator_ap2112](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_b8ff7a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.47in 320x172 Round Rectangle TFT · b8ff7a](../../../oomp_project_github_adafruit_adafruit_1_47in_320x172_round_rectangle_tft_pcb_adafruit_1_47in_320x172_round_rectangle_tft_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8ff7a&block=B4) | [layout_001](layout_001/README.md) | IC2, C1, C4 | proposed |
| [Adafruit 1.54inch 240x240 · 4c38ed](../../../oomp_project_github_adafruit_adafruit_1_54_inch_240x240_tft_pcb_adafruit_1_54inch_240x240_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c38ed&block=B4) | [layout_002](layout_002/README.md) | IC2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b8ff7a B4">](circuit.svg)

Diagram from b8ff7a · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b8ff7a | IC2 · VIN | Input bypass · C1 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8ff7a&block=B4) |
| b8ff7a | IC2 · VOUT | Output bypass · C4 10uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b8ff7a&block=B4) |
| 4c38ed | IC2 · VIN | Input bypass · C1 10uF · VIN to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c38ed&block=B4) |
| 4c38ed | IC2 · VOUT | Output bypass · C2 10uF · +3V3 to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4c38ed&block=B4) |

## Components

AP2112, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [b8ff7a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_47in_320x172_round_rectangle_tft_pcb_adafruit_1_47in_320x172_round_rectangle_tft_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112_adafruit_adaf_b8ff7a`
<!-- block-examples:end -->

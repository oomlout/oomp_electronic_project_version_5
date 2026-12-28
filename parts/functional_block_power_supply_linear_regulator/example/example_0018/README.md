<!-- block-examples:start -->
# Linear regulator · APA2112-3.3 · Example 18

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_aa4a21

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 3.2in TFT 320x240 · aa4a21](../../../oomp_project_github_adafruit_adafruit_3_2_tft_breakout_pcb_adafruit_3_2in_tft_320x240_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B10) | layout_001 | IC1, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on aa4a21 B10">](circuit.svg)

Diagram from aa4a21 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| aa4a21 | IC1 · VIN | Input bypass · C5 10uF · +5V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B10) |
| aa4a21 | IC1 · VOUT | Output bypass · C3 10uF · VCC to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aa4a21&block=B10) |

## Components

APA2112-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [aa4a21 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_3_2_tft_breakout_pcb_adafruit_3_2in_tft_320x240_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_aa4a21`
<!-- block-examples:end -->

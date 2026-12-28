<!-- block-examples:start -->
# Linear regulator · mic5225-3.3 · Example 11

[functional_block_power_supply_linear_regulator_mic522533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_5a5393

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TFT144 Breakout · 5a5393](../../../oomp_project_github_adafruit_adafruit_1_44_tft_breakout_pcb_adafruit_tft144_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B3) | layout_001 | IC2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5a5393 B3">](circuit.svg)

Diagram from 5a5393 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5a5393 | IC2 · VIN | Input bypass · C1 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B3) |
| 5a5393 | IC2 · VOUT | Output bypass · C2 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5a5393&block=B3) |

## Components

mic5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [5a5393 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_44_tft_breakout_pcb_adafruit_tft144_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic522533_adafruit_adaf_5a5393`
<!-- block-examples:end -->

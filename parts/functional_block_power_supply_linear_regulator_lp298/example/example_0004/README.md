<!-- block-examples:start -->
# Linear regulator · LP298XS · Example 4

[functional_block_power_supply_linear_regulator_lp298](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f23141

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [1.8 Inch TFT Breakout · f23141](../../../oomp_project_github_adafruit_adafruit_1_8_inch_tft_breakout_pcb_1_8_inch_tft_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f23141&block=B3) | layout_001 | IC2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f23141 B3">](circuit.svg)

Diagram from f23141 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f23141 | IC2 · VIN | Input bypass · C1 10uF · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f23141&block=B3) |
| f23141 | IC2 · VOUT | Output bypass · C2 10uF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f23141&block=B3) |

## Components

LP298XS, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f23141 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_8_inch_tft_breakout_pcb_1_8_inch_tft_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lp298_adafruit_adaf_f23141`
<!-- block-examples:end -->

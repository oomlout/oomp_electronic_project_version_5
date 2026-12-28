<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 27

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_f37081

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 2.8 TFT Breakout · f37081](../../../oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_2_8_tft_breakout_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B8) | [layout_001](layout_001/README.md) | IC1, C3, C5 | proposed |
| [Adafruit 2.8 inch TFT w Capacitive Touch · 9f757f](../../../oomp_project_github_adafruit_adafruit_2_8_tft_with_capacitive_touch_pcb_adafruit_2_8_inch_tft_w_capacitive_touch_current/README.md#inside-the-board) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f757f&block=B14) | [layout_002](layout_002/README.md) | IC1, C3, C5 | proposed |
| [Adafruit 3.5in 480x320 Resistive Touch · e2a1e0](../../../oomp_project_github_adafruit_3_5inch_tft_breakout_pcb_adafruit_3_5in_480x320_resistive_touch_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B5) | [layout_003](layout_003/README.md) | IC1, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f37081 B8">](circuit.svg)

Diagram from f37081 · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f37081 | IC1 · VIN | Input bypass · C5 10uF · +5V to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B8) |
| f37081 | IC1 · VOUT | Output bypass · C3 10uF · VCC to GND | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f37081&block=B8) |
| 9f757f | IC1 · VIN | Input bypass · C5 10uF · +5V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f757f&block=B14) |
| 9f757f | IC1 · VOUT | Output bypass · C3 10uF · VCC to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9f757f&block=B14) |
| e2a1e0 | IC1 · VIN | Input bypass · C5 10uF · +5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B5) |
| e2a1e0 | IC1 · VOUT | Output bypass · C3 10uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2a1e0&block=B5) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [f37081 analysis](../../../../parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_2_8_tft_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_f37081`
<!-- block-examples:end -->

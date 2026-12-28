<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 11

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_42048c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 2.4in TFT Breakout · 42048c](../../../oomp_project_github_adafruit_adafruit_2_4_tft_breakout_pcb_adafruit_2_4in_tft_breakout_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42048c&block=B12) | layout_001 | IC1, C1, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 42048c B12">](circuit.svg)

Diagram from 42048c · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 42048c | IC1 · VIN | Input bypass · C5 10uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42048c&block=B12) |
| 42048c | IC1 · VOUT | Output bypass · C1 0.1uF · +3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42048c&block=B12) |
| 42048c | IC1 · VOUT | Output bypass · C3 10uF · +3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=42048c&block=B12) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [42048c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_2_4_tft_breakout_pcb_adafruit_2_4in_tft_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_42048c`
<!-- block-examples:end -->

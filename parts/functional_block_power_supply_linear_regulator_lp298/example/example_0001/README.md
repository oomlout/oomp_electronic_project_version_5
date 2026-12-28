<!-- block-examples:start -->
# Linear regulator · LP298XS · Example 1

[functional_block_power_supply_linear_regulator_lp298](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_260c02

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit tftlcd8bit · 260c02](../../../oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B3) | layout_001 | IC1, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 260c02 B3">](circuit.svg)

Diagram from 260c02 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 260c02 | IC1 · VIN | Input bypass · C5 2.2uF+ · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B3) |
| 260c02 | IC1 · VOUT | Output bypass · C3 0.1uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=260c02&block=B3) |

## Components

LP298XS, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_2_2_micro_farad](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad)

First listed board · [260c02 analysis](../../../../parts/oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_tftlcd8bit_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lp298_adafruit_adaf_260c02`
<!-- block-examples:end -->

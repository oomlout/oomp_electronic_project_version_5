<!-- block-examples:start -->
# Linear regulator · VREG_SOT23-5 · Example 9

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_75c0c5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit OLED 128x32 Mono · 75c0c5](../../../oomp_project_github_adafruit_adafruit_128x32_spi_oled_breakout_board_pcb_adafruit_oled_128x32_mono_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c0c5&block=B2) | layout_001 | U2, C3, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 75c0c5 B2">](circuit.svg)

Diagram from 75c0c5 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 75c0c5 | U2 · IN | Input bypass · C7 2.2uF · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c0c5&block=B2) |
| 75c0c5 | U2 · OUT | Output bypass · C3 1.0uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c0c5&block=B2) |

## Components

VREG_SOT23-5, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0805_2_2_micro_farad](https://oom.lt/electronic_capacitor_0805_2_2_micro_farad)

First listed board · [75c0c5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_128x32_spi_oled_breakout_board_pcb_adafruit_oled_128x32_mono_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_adafruit_adaf_75c0c5`
<!-- block-examples:end -->

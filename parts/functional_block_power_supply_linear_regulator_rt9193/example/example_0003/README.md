<!-- block-examples:start -->
# Linear regulator · RT9193 · Example 3

[functional_block_power_supply_linear_regulator_rt9193](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7970c5_b4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit TCS34725 · 7970c5](../../../oomp_project_github_adafruit_adafruit_tcs34725_color_sensor_breakout_pcb_adafruit_tcs34725_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7970c5&block=B3) | layout_001 | U2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7970c5 B3">](circuit.svg)

Diagram from 7970c5 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7970c5 | U2 · IN | Input bypass · C3 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7970c5&block=B3) |
| 7970c5 | U2 · OUT | Output bypass · C2 10µF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7970c5&block=B3) |

## Components

RT9193, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [7970c5 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_tcs34725_color_sensor_breakout_pcb_adafruit_tcs34725_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9193_adafruit_adaf_7970c5_b4`
<!-- block-examples:end -->

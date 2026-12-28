<!-- block-examples:start -->
# Switching converter · FAN5331SX · Example 1

[functional_block_power_supply_switching_converter_boost](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_11b53a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.27 128x96 RGB OLED · 11b53a](../../../oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11b53a&block=B3) | layout_001 | U3, L1, D2, C1, R6, R7, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 11b53a B3">](circuit.svg)

Diagram from 11b53a · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 11b53a | U3 · VIN | Input bypass · C7 10uF · 3.3V to GND (inferred, 2.77 mm) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11b53a&block=B9) |

## Components

FAN5331SX, 10uH, BAT54T1G, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0805_100000_ohm](https://oom.lt/electronic_resistor_0805_100000_ohm), [electronic_resistor_0805_10000_ohm](https://oom.lt/electronic_resistor_0805_10000_ohm), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad)

First listed board · [11b53a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_27inch_color_oled_breakout_pcb_adafruit_1_27_128x96_rgb_oled_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_adafruit_adaf_11b53a`
<!-- block-examples:end -->

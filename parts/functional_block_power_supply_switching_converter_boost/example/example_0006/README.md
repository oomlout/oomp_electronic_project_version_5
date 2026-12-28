<!-- block-examples:start -->
# Switching converter · FAN5331SX · Example 6

[functional_block_power_supply_switching_converter_boost](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_aea37d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 1.5 128x128 RGB OLED · aea37d](../../../oomp_project_github_adafruit_adafruit_1_5inch_color_oled_pcb_adafruit_1_5_128x128_rgb_oled_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B3) | layout_001 | U3, L1, D2, C1, R6, R7, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on aea37d B3">](circuit.svg)

Diagram from aea37d · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| aea37d | U3 · VIN | Input bypass · C7 10uF · 3.3V to GND (inferred, 2.84 mm) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=aea37d&block=B10) |

## Components

FAN5331SX, 10uH, BAT54T1G, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0805_100000_ohm](https://oom.lt/electronic_resistor_0805_100000_ohm), [electronic_resistor_0805_10000_ohm](https://oom.lt/electronic_resistor_0805_10000_ohm), [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad)

First listed board · [aea37d analysis](../../../../parts/oomp_project_github_adafruit_adafruit_1_5inch_color_oled_pcb_adafruit_1_5_128x128_rgb_oled_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_adafruit_adaf_aea37d`
<!-- block-examples:end -->

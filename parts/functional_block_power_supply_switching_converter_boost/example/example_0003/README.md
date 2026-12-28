<!-- block-examples:start -->
# Switching converter · FAN5331SX · Example 3

[functional_block_power_supply_switching_converter_boost](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_480c7c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Grayscale 1.5 inch 128x128 OLED · 480c7c](../../../oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480c7c&block=B2) | [layout_001](layout_001/README.md) | U3, L1, D2, C16, R6, R7, C8 | proposed |
| [Adafruit Monochrome 1.12in 128x128 OLED · ee9b72](../../../oomp_project_github_adafruit_adafruit_1_12in_128x128_oled_pcb_adafruit_monochrome_1_12in_128x128_oled_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee9b72&block=B2) | [layout_002](layout_002/README.md) | U3, L1, D2, C16, R6, R7, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 480c7c B2">](circuit.svg)

Diagram from 480c7c · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 480c7c | U3 · VIN | Input bypass · C7 10uF · VCC to GND (inferred, 1.96 mm) | [B16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=480c7c&block=B16) |
| ee9b72 | U3 · VIN | Input bypass · C7 10uF · VCC to GND (inferred, 2.07 mm) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ee9b72&block=B15) |

## Components

FAN5331SX, 10uH, MBR120, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_10000_ohm](https://oom.lt/electronic_resistor_0603_10000_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [480c7c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_grayscale_1_5_inch_128x128_oled_pcb_adafruit_grayscale_1_5_inch_128x128_oled_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_adafruit_adaf_480c7c`
<!-- block-examples:end -->

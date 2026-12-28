<!-- block-examples:start -->
# Switching converter · FAN5331SX · Example 7

[functional_block_power_supply_switching_converter_boost](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_b35e43

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit 128x64 OLED Feather Wing · b35e43](../../../oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_128x64_oled_feather_wing_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B3) | layout_001 | U1, L1, D1, R5, R6, C2, C3, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b35e43 B3">](circuit.svg)

Diagram from b35e43 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b35e43 | U1 · VIN | Input bypass · C1 10uF · 3.3V to GND (inferred, 1.75 mm) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b35e43&block=B15) |

## Components

FAN5331SX, 10uH, MBR120, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_12000_ohm](https://oom.lt/electronic_resistor_0603_12000_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [b35e43 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_oled_feather_wing_pcb_adafruit_128x64_oled_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_adafruit_adaf_b35e43`
<!-- block-examples:end -->

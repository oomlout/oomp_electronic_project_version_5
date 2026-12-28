<!-- block-examples:start -->
# Switching converter · TPS61023 · Example 5

[functional_block_power_supply_switching_converter_boost_tps61023](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_fa5936

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit USB Host Feather Wing · fa5936](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B3) | layout_001 | IC1, L1, R4, R6, R7, C1, C4, C5, C6, C7, SJ1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fa5936 B3">](circuit.svg)

Diagram from fa5936 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fa5936 | IC1 · VIN | Input bypass · C1 10uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B3) |
| fa5936 | IC1 · VIN | Input bypass · C5 0.1uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B3) |
| fa5936 | IC1 · VIN | Input bypass · C6 22uF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B3) |
| fa5936 | IC1 · VOUT | Output bypass · C4 22uF · 5.0V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B3) |
| fa5936 | IC1 · VOUT | Output bypass · C7 22uF · 5.0V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B3) |

## Components

TPS61023, 1uH, [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_resistor_0603_732000_ohm](https://oom.lt/electronic_resistor_0603_732000_ohm), [electronic_resistor_0603_100000_ohm](https://oom.lt/electronic_resistor_0603_100000_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), SOLDERJUMPER

First listed board · [fa5936 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61023_adafruit_adaf_fa5936`
<!-- block-examples:end -->

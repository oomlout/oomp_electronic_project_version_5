<!-- block-examples:start -->
# Usb host · MAX3421E · Example 2

[functional_block_communication_usb_host_max3421e](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_fa5936

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit USB Host Feather Wing · fa5936](../../../oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B1) | layout_001 | U1, R1, R3, R2, C2, C3, C18, C24 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on fa5936 B1">](circuit.svg)

Diagram from fa5936 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| fa5936 | U1 · VCC | Local bypass · C18 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B1) |
| fa5936 | U1 · VCC | Local bypass · C2 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B1) |
| fa5936 | U1 · VCC | Local bypass · C3 0.1uF · 3.3V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa5936&block=B1) |

## Components

MAX3421E, [electronic_resistor_0603_22_ohm](https://oom.lt/electronic_resistor_0603_22_ohm), [electronic_resistor_0603_22_ohm](https://oom.lt/electronic_resistor_0603_22_ohm), [electronic_resistor_0603_10000_ohm](https://oom.lt/electronic_resistor_0603_10000_ohm), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [fa5936 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_usb_host_feather_wing_pcb_adafruit_usb_host_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_host_max3421e_adafruit_adaf_fa5936`
<!-- block-examples:end -->

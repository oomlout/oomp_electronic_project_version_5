<!-- block-examples:start -->
# Switching converter · TPS61023 · Example 1

[functional_block_power_supply_switching_converter_boost_tps61023](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_358d68

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather RP2040 USB Host · 358d68](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B6) | layout_001 | IC2, L1, C19, C21, C22, C26, C27, C28, R14, R15, R16 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 358d68 B6">](circuit.svg)

Diagram from 358d68 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 358d68 | IC2 · VIN | Input bypass · C21 22uF · VHI to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B6) |
| 358d68 | IC2 · VIN | Input bypass · C27 0.1uF · VHI to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B6) |
| 358d68 | IC2 · VIN | Input bypass · C28 10uF/16V · VHI to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B6) |
| 358d68 | IC2 · VOUT | Output bypass · C19 22uF · 5.0V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B6) |
| 358d68 | IC2 · VOUT | Output bypass · C22 22uF · 5.0V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B6) |
| 358d68 | IC2 · VOUT | Output bypass · C26 0.1uF · 5.0V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B6) |

## Components

TPS61023, 1uH, [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0805_22_micro_farad](https://oom.lt/electronic_capacitor_0805_22_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm), 732K, [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm)

First listed board · [358d68 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_switching_converter_boost_tps61023_adafruit_adaf_358d68`
<!-- block-examples:end -->

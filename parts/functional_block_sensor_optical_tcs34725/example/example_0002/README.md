<!-- block-examples:start -->
# Optical sensor · TCS34725 · Example 2

[functional_block_sensor_optical_tcs34725](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_90f004_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Flora TCS34725 · 90f004](../../../oomp_project_github_adafruit_adafruit_flora_tcs34725_color_sensor_pcb_adafruit_flora_tcs34725_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90f004&block=B3) | layout_001 | U1, C1 | proposed |
| [Adafruit Flora TCS34725 · a43686](../../../oomp_project_github_adafruit_adafruit_tcs34725_color_sensor_breakout_pcb_adafruit_flora_tcs34725_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a43686&block=B3) | layout_001 | U1, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 90f004 B3">](circuit.svg)

Diagram from 90f004 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 90f004 | U1 · VDD | Local bypass · C1 0.1µF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=90f004&block=B3) |
| a43686 | U1 · VDD | Local bypass · C1 0.1µF · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a43686&block=B3) |

## Components

TCS34725, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad)

First listed board · [90f004 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_flora_tcs34725_color_sensor_pcb_adafruit_flora_tcs34725_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_optical_tcs34725_adafruit_adaf_90f004_b3`
<!-- block-examples:end -->

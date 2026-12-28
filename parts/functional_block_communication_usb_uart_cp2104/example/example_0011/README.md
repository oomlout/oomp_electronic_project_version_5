<!-- block-examples:start -->
# Usb uart · CP2104 · Example 11

[functional_block_communication_usb_uart_cp2104](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e2d1f7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit HUZZAH32 ESP32 Feather · e2d1f7](../../../oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d1f7&block=B10) | layout_001 | IC1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e2d1f7 B10">](circuit.svg)

Diagram from e2d1f7 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e2d1f7 | IC1 · VIO | Local bypass · C1 10uF · 3.3V to GND (inferred, 3.21 mm) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d1f7&block=B15) |
| e2d1f7 | IC1 · VIO | Local bypass · C7 1uF · 3.3V to GND (inferred, 1.70 mm) | [B16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2d1f7&block=B16) |

## Components

CP2104

First listed board · [e2d1f7 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_huzzah32_esp32_feather_pcb_adafruit_huzzah32_esp32_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_cp2104_adafruit_adaf_e2d1f7`
<!-- block-examples:end -->

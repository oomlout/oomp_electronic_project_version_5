<!-- block-examples:start -->
# Usb uart · FT232RL · Example 3

[functional_block_communication_usb_uart_ft232](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_7cf135

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [FTDI Friend Rev B · 7cf135](../../../oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_b_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7cf135&block=B7) | layout_001 | IC1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7cf135 B7">](circuit.svg)

Diagram from 7cf135 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7cf135 | IC1 · VCC | Local bypass · C1 10uF · +5V to GND (inferred, 3.13 mm) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7cf135&block=B12) |
| 7cf135 | IC1 · VCC | Local bypass · C2 0.1uF · +5V to GND (inferred, 2.73 mm) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7cf135&block=B10) |

## Components

FT232RL

First listed board · [7cf135 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_ft232_adafruit_adaf_7cf135`
<!-- block-examples:end -->

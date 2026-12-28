<!-- block-examples:start -->
# Usb uart · FT232RL · Example 2

[functional_block_communication_usb_uart_ft232](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_75c7ec

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [FTDI Friend Rev A · 75c7ec](../../../oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_a_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B7) | layout_001 | IC1 | proposed |
| [FTDI Friend Rev A · d13797](../../../oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_a_rev_a/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d13797&block=B7) | layout_001 | IC1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 75c7ec B7">](circuit.svg)

Diagram from 75c7ec · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 75c7ec | IC1 · VCC | Local bypass · C2 0.1uF · +5V to GND (inferred, 2.77 mm) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=75c7ec&block=B10) |
| d13797 | IC1 · VCC | Local bypass · C2 0.1uF · +5V to GND (inferred, 2.77 mm) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d13797&block=B10) |

## Components

FT232RL

First listed board · [75c7ec analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ftdi_friend_pcb_ftdi_friend_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_uart_ft232_adafruit_adaf_75c7ec`
<!-- block-examples:end -->

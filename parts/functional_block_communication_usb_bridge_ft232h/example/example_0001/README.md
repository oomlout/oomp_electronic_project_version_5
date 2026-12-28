<!-- block-examples:start -->
# Usb bridge · FT232HQ · Example 1

[functional_block_communication_usb_bridge_ft232h](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_3fe99a

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit FT232 H Original · 3fe99a](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3fe99a&block=B10) | layout_001 | IC2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3fe99a B10">](circuit.svg)

Diagram from 3fe99a · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3fe99a | IC2 · VCCA | Local bypass · C2 0.1uF · VCCA to GND (inferred, 3.06 mm) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3fe99a&block=B14) |
| 3fe99a | IC2 · VCCIO | Local bypass · C6 0.1uF · +3V3 to GND (inferred, 3.16 mm) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3fe99a&block=B15) |

## Components

FT232HQ

First listed board · [3fe99a analysis](../../../../parts/oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_original_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_bridge_ft232h_adafruit_adaf_3fe99a`
<!-- block-examples:end -->

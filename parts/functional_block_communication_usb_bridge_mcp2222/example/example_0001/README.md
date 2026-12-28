<!-- block-examples:start -->
# Usb bridge · MCP2222-I/REB · Example 1

[functional_block_communication_usb_bridge_mcp2222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_33555c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MCP2222 Breakout - General Purpose USB to GPIO/SPI/I2C - Stemma QT / Qwiic · 33555c](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=33555c&block=B8) | layout_001 | IC1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 33555c B8">](circuit.svg)

Diagram from 33555c · B8. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 33555c | IC1 · VUSB | Local bypass · C2 0.47uF · VUSB to GND (inferred, 1.65 mm) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=33555c&block=B13) |
| 33555c | IC1 · VDD | Local bypass · C6 1uF · VCC to GND (inferred, 2.76 mm) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=33555c&block=B14) |

## Components

MCP2222-I/REB

First listed board · [33555c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_usb_bridge_mcp2222_adafruit_adaf_33555c`
<!-- block-examples:end -->

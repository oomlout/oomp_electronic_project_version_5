<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 4

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_22118c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather RP2040 RFM · 22118c](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_rfm_pcb_adafruit_feather_rp2040_rfm_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22118c&block=B1) | layout_001 | U3, R8 | proposed |
| [Adafruit Feather RP2040 Think Ink · dc3a29](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_think_ink_adafruit_feather_rp2040_think_ink_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc3a29&block=B1) | layout_001 | U3, R8 | proposed |
| [Adafruit RP2040 CAN Bus Feather · 02a790](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B1) | layout_001 | U3, R8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 22118c B1">](circuit.svg)

Diagram from 22118c · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 22118c | U3 · VBAT | Local bypass · C20 10uF · VBAT to GND (inferred, 1.67 mm) | [B39](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=22118c&block=B39) |
| dc3a29 | U3 · VBAT | Local bypass · C20 10uF/16V · VBAT to GND (inferred, 1.67 mm) | [B50](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc3a29&block=B50) |
| 02a790 | U3 · VBAT | Local bypass · C20 10uF/16V · VBAT to GND (inferred, 1.67 mm) | [B51](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B51) |

## Components

MCP73831T-2ACI/OT, [electronic_resistor_0402_5100_ohm](https://oom.lt/electronic_resistor_0402_5100_ohm)

First listed board · [22118c analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_rp2040_rfm_pcb_adafruit_feather_rp2040_rfm_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_adafruit_adaf_22118c`
<!-- block-examples:end -->

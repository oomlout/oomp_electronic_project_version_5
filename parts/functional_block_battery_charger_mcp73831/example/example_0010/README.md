<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 10

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_52d1e8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Feather RP2040 Adalogger · 52d1e8](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52d1e8&block=B4) | layout_001 | U3, R8, C20 | proposed |
| [Adafruit Feather RP2040 USB Host · 358d68](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_usb_host_pcb_adafruit_feather_rp2040_usb_host_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B4) | layout_001 | U3, R8, C20 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 52d1e8 B4">](circuit.svg)

Diagram from 52d1e8 · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 52d1e8 | U3 · VBAT | Local bypass · C20 10uF/16V · VBAT to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=52d1e8&block=B4) |
| 358d68 | U3 · VBAT | Local bypass · C20 10uF/16V · VBAT to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=358d68&block=B4) |

## Components

MCP73831T-2ACI/OT, [electronic_resistor_0402_5100_ohm](https://oom.lt/electronic_resistor_0402_5100_ohm), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [52d1e8 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_feather_rp2040_adalogger_pcb_adafruit_feather_rp2040_adalogger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_adafruit_adaf_52d1e8`
<!-- block-examples:end -->

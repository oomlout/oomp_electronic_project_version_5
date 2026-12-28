<!-- block-examples:start -->
# Can · MCP25625 · Example 1

[functional_block_communication_can_controller](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_02a790

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit RP2040 CAN Bus Feather · 02a790](../../../oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/README.md#inside-the-board) | [B33](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B33) | layout_001 | IC4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 02a790 B33">](circuit.svg)

Diagram from 02a790 · B33. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 02a790 | IC4 · VDDA | Local bypass · C16 10uF/16V · 5.0V to GND (inferred, 2.39 mm) | [B49](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B49) |
| 02a790 | IC4 · VDDA | Local bypass · C26 0.1uF · 5.0V to GND (inferred, 1.05 mm) | [B46](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B46) |
| 02a790 | IC4 · VDD | Local bypass · C27 0.1uF · +3V3 to GND (inferred, 2.25 mm) | [B47](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B47) |
| 02a790 | IC4 · VIO | Local bypass · C28 10uF/16V · +3V3 to GND (inferred, 2.20 mm) | [B52](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02a790&block=B52) |

## Components

MCP25625

First listed board · [02a790 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_rp2040_can_bus_feather_pcb_adafruit_rp2040_can_bus_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_communication_can_controller_adafruit_adaf_02a790`
<!-- block-examples:end -->

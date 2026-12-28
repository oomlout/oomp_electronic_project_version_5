<!-- block-examples:start -->
# Charger · MCP73831T-2ACI/OT · Example 13

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_761f00

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit WICED Wi Fi Feather · 761f00](../../../oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761f00&block=B3) | [layout_001](layout_001/README.md) | U3, R8 | proposed |
| [Adafruit Feather n RF52840 Sense · 09ee16](../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09ee16&block=B1) | [layout_002](layout_002/README.md) | U3, R4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 761f00 B3">](circuit.svg)

Diagram from 761f00 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 761f00 | U3 · VBAT | Local bypass · C3 10µF · VBAT to GND (inferred, 2.32 mm) | [B19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761f00&block=B19) |
| 09ee16 | U3 · VBAT | Local bypass · C9 10uF · VBAT to GND (inferred, 1.82 mm) | [B34](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09ee16&block=B34) |

## Components

MCP73831T-2ACI/OT, [electronic_resistor_0603_4700_ohm](https://oom.lt/electronic_resistor_0603_4700_ohm)

First listed board · [761f00 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_wiced_wi_fi_feather_pcb_adafruit_wiced_wi_fi_feather_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_adafruit_adaf_761f00`
<!-- block-examples:end -->

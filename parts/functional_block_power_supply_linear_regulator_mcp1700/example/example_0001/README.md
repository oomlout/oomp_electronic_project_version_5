<!-- block-examples:start -->
# Linear regulator · MCP1700-330 · Example 1

[functional_block_power_supply_linear_regulator_mcp1700](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_92bf95

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Datalogger Shield · 92bf95](../../../oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B5) | layout_001 | IC1, C3, C1 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 92bf95 B5">](circuit.svg)

Diagram from 92bf95 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 92bf95 | IC1 · IN | Input bypass · C1 100uF/6V · +5V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B5) |
| 92bf95 | IC1 · OUT | Output bypass · C3 0.1uF · +3V3 to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=92bf95&block=B5) |

## Components

MCP1700-330, 0.1uF, 100uF/6V

First listed board · [92bf95 analysis](../../../../parts/oomp_project_github_adafruit_data_logger_shield_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mcp1700_adafruit_adaf_92bf95`
<!-- block-examples:end -->

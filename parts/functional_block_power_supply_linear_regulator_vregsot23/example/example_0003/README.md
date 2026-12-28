<!-- block-examples:start -->
# Linear regulator · MCP1824T-3302E/OT · Example 3

[functional_block_power_supply_linear_regulator_vregsot23](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_5cbddb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit Sharp Memory Display · 5cbddb](../../../oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_sharp_memory_display_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cbddb&block=B3) | layout_001 | U2, C4, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5cbddb B3">](circuit.svg)

Diagram from 5cbddb · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5cbddb | U2 · IN | Input bypass · C4 10µF · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cbddb&block=B3) |
| 5cbddb | U2 · OUT | Output bypass · C5 10µF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cbddb&block=B3) |

## Components

MCP1824T-3302E/OT, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [5cbddb analysis](../../../../parts/oomp_project_github_adafruit_adafruit_sharp_memory_display_pcbs_adafruit_sharp_memory_display_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_vregsot23_adafruit_adaf_5cbddb`
<!-- block-examples:end -->

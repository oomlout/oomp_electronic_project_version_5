<!-- block-examples:start -->
# Charger · MCP73831 · Example 39

[functional_block_battery_charger_mcp73831](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_267692

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Artemis Thing Plus · 267692](../../../oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267692&block=B2) | [layout_001](layout_001/README.md) | U1, R2, C2, C3 | proposed |
| [exp Lo Ra BLE Thing Plus · 11dbdf](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11dbdf&block=B3) | [layout_002](layout_002/README.md) | U1, R2, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 267692 B2">](circuit.svg)

Diagram from 267692 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 267692 | U1 · VBAT | Local bypass · C3 4.7uF · V_BATT to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267692&block=B2) |
| 11dbdf | U1 · VBAT | Local bypass · C3 4.7uF · V_BATT to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=11dbdf&block=B3) |

## Components

MCP73831, [electronic_resistor_0603_2000_ohm](https://oom.lt/electronic_resistor_0603_2000_ohm), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad), [electronic_capacitor_0603_4_7_micro_farad](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad)

First listed board · [267692 analysis](../../../../parts/oomp_project_github_sparkfun_artemis_thing_plus_artemis_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_battery_charger_mcp73831_sparkfun_spar_267692`
<!-- block-examples:end -->

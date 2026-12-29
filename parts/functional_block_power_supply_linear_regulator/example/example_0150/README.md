<!-- block-examples:start -->
# 5 V regulator · VREG-TS1117CW-5V · Example 150

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_761900

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [BreadBoard-Power-Supply_v10 · 761900](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B2) | layout_001 | IC1, C1, C3, C6, C7 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 761900 B2">](circuit.svg)

Diagram from 761900 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 761900 | IC1 · VIN | Input bypass · C1 4u7/25V · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B2) |
| 761900 | IC1 · VIN | Input bypass · C3 100n · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B2) |
| 761900 | IC1 · VOUT | Output bypass · C6 100n · +5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B2) |
| 761900 | IC1 · VOUT | Output bypass · C7 4u7 · +5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B2) |

## Components

VREG-TS1117CW-5V, [electronic_capacitor_1206_4_7_micro_farad](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad)

First listed board · [761900 analysis](../../../../parts/oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_watterott_watt_761900`
<!-- block-examples:end -->

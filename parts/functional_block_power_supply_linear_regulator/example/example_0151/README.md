<!-- block-examples:start -->
# 3.3 V regulator · VREG-TS1117CW-3V3 · Example 151

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_761900_b3

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [BreadBoard-Power-Supply_v10 · 761900](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B3) | layout_001 | IC2, C2, C4, C5, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 761900 B3">](circuit.svg)

Diagram from 761900 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 761900 | IC2 · VIN | Input bypass · C2 4u7/25V · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B3) |
| 761900 | IC2 · VIN | Input bypass · C4 100n · VIN to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B3) |
| 761900 | IC2 · VOUT | Output bypass · C5 100n · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B3) |
| 761900 | IC2 · VOUT | Output bypass · C8 4u7 · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900&block=B3) |

## Components

VREG-TS1117CW-3V3, [electronic_capacitor_1206_4_7_micro_farad](https://oom.lt/electronic_capacitor_1206_4_7_micro_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_4_7_micro_farad](https://oom.lt/electronic_capacitor_0402_4_7_micro_farad)

First listed board · [761900 analysis](../../../../parts/oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_watterott_watt_761900_b3`
<!-- block-examples:end -->

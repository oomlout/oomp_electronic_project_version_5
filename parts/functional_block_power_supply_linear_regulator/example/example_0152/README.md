<!-- block-examples:start -->
# 3.3 V regulator · VREG-TS1117CW-3V3 · Example 152

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · watterott / watt_550245

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [ESP-WROOM02-Breakout_v10 · 550245](../../../oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B3) | layout_001 | IC2, C6, C7, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 550245 B3">](circuit.svg)

Diagram from 550245 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 550245 | IC2 · VIN | Input bypass · C7 47u · +5V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B3) |
| 550245 | IC2 · VOUT | Output bypass · C6 100n · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B3) |
| 550245 | IC2 · VOUT | Output bypass · C8 47u · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B3) |
| 550245 | IC2 · VOUT | Output bypass · C9 nc · +3V3 to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=550245&block=B3) |

## Components

VREG-TS1117CW-3V3, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_47_micro_farad](https://oom.lt/electronic_capacitor_1206_47_micro_farad), [electronic_capacitor_1206_47_micro_farad](https://oom.lt/electronic_capacitor_1206_47_micro_farad), nc

First listed board · [550245 analysis](../../../../parts/oomp_project_github_watterott_esp_wroom_breakout_esp_wroom02_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_watterott_watt_550245`
<!-- block-examples:end -->

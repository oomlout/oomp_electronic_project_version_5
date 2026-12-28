<!-- block-examples:start -->
# Linear regulator · AP7361C-33 · Example 40

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_0833c8

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod Datalogging Carrier Board · 0833c8](../../../oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0833c8&block=B7) | layout_001 | U5, C1, C13, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0833c8 B7">](circuit.svg)

Diagram from 0833c8 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0833c8 | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0833c8&block=B7) |
| 0833c8 | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0833c8&block=B7) |
| 0833c8 | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0833c8&block=B7) |

## Components

AP7361C-33, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), 10uF

First listed board · [0833c8 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_data_logging_carrier_micro_mod_datalogging_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_0833c8`
<!-- block-examples:end -->

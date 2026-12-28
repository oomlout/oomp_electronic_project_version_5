<!-- block-examples:start -->
# Linear regulator · AP7361C-33FGE · Example 106

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c7b93c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Machine Learning MM Carrier · c7b93c](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B6) | [layout_001](layout_001/README.md) | U5, C1, C13, C2 | proposed |
| [Micro Mod Asset Tracker · f72512](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f72512&block=B12) | [layout_002](layout_002/README.md) | U5, C1, C13, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c7b93c B6">](circuit.svg)

Diagram from c7b93c · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c7b93c | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B6) |
| c7b93c | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B6) |
| c7b93c | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c7b93c&block=B6) |
| f72512 | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f72512&block=B12) |
| f72512 | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f72512&block=B12) |
| f72512 | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f72512&block=B12) |

## Components

AP7361C-33FGE, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), 10uF

First listed board · [c7b93c analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_c7b93c`
<!-- block-examples:end -->

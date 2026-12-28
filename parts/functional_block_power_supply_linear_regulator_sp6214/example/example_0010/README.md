<!-- block-examples:start -->
# Linear regulator · 1.8V/100mA · Example 10

[functional_block_power_supply_linear_regulator_sp6214](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f72512

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod Asset Tracker · f72512](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/README.md#inside-the-board) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f72512&block=B14) | layout_001 | U14, C53, C54 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f72512 B14">](circuit.svg)

Diagram from f72512 · B14. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f72512 | U14 · IN | Input bypass · C54 1.0uF · 3.3V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f72512&block=B14) |
| f72512 | U14 · OUT | Output bypass · C53 1.0uF · 1.8V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f72512&block=B14) |

## Components

1.8V/100mA, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [f72512 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sp6214_sparkfun_spar_f72512`
<!-- block-examples:end -->

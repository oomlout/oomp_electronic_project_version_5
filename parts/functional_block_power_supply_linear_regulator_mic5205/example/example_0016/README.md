<!-- block-examples:start -->
# Linear regulator · 3.3V/150mA · Example 16

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_cfd3a9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Motion Board · cfd3a9](../../../oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B6) | layout_001 | U2, C6, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on cfd3a9 B6">](circuit.svg)

Diagram from cfd3a9 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| cfd3a9 | U2 · IN | Input bypass · C5 2.2uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B6) |
| cfd3a9 | U2 · IN | Input bypass · C6 0.1uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B6) |

## Components

3.3V/150mA, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [cfd3a9 analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_cfd3a9`
<!-- block-examples:end -->

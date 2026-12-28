<!-- block-examples:start -->
# Linear regulator · AP7361C-33 · Example 102

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b48389

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Micro Mod ATP Carrier Board · b48389](../../../oomp_project_github_sparkfun_micro_mod_atp_carrier_board_micro_mod_atp_carrier_board_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b48389&block=B6) | layout_001 | U5, C1, C13, C2 | proposed |
| [Micro Mod ATP Constellation · 847aee](../../../oomp_project_github_sparkfun_micro_mod_atp_carrier_board_promo_constellation_micro_mod_atp_constellation_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B6) | layout_001 | U5, C1, C13, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b48389 B6">](circuit.svg)

Diagram from b48389 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b48389 | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b48389&block=B6) |
| b48389 | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b48389&block=B6) |
| b48389 | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b48389&block=B6) |
| 847aee | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B6) |
| 847aee | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B6) |
| 847aee | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=847aee&block=B6) |

## Components

AP7361C-33, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), 10uF

First listed board · [b48389 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_atp_carrier_board_micro_mod_atp_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_b48389`
<!-- block-examples:end -->

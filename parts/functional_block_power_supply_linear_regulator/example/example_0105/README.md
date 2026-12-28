<!-- block-examples:start -->
# Linear regulator · AP7361C-33 · Example 105

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_c66d18

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [F9 P Carrier Board · c66d18](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c66d18&block=B12) | layout_001 | U5, C1, C13, C2 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on c66d18 B12">](circuit.svg)

Diagram from c66d18 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| c66d18 | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c66d18&block=B12) |
| c66d18 | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c66d18&block=B12) |
| c66d18 | U5 · IN | Input bypass · C2 10uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c66d18&block=B12) |

## Components

AP7361C-33, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), 10uF

First listed board · [c66d18 analysis](../../../../parts/oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_c66d18`
<!-- block-examples:end -->

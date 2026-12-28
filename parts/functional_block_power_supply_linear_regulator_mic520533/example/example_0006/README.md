<!-- block-examples:start -->
# Linear regulator · 3.3V/150mA · Example 6

[functional_block_power_supply_linear_regulator_mic520533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_65bfe5

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Accelerometer Input Board · 65bfe5](../../../oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B5) | layout_001 | U2, C6, C5 | partial |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 65bfe5 B5">](circuit.svg)

Diagram from 65bfe5 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 65bfe5 | U2 · IN | Input bypass · C5 2.2uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B5) |
| 65bfe5 | U2 · IN | Input bypass · C6 0.1uF · VIN to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=65bfe5&block=B5) |

## Components

3.3V/150mA, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [65bfe5 analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_accelerometer_input_board_spectacle_accelerometer_input_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic520533_sparkfun_spar_65bfe5`
<!-- block-examples:end -->

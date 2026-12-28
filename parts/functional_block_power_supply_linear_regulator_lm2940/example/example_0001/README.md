<!-- block-examples:start -->
# Linear regulator · LM2940CT-5.0 · Example 1

[functional_block_power_supply_linear_regulator_lm2940](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_089c8d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Raspi Robot Board · 089c8d](../../../oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B1) | layout_001 | IC2, C2, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 089c8d B1">](circuit.svg)

Diagram from 089c8d · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 089c8d | IC2 · IN | Input bypass · C2 220uF · VIN to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B1) |
| 089c8d | IC2 · OUT | Output bypass · C1 100uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B1) |
| 089c8d | IC2 · OUT | Output bypass · C3 0.1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=089c8d&block=B1) |

## Components

LM2940CT-5.0, 220uF, 100uF, 0.1uF

First listed board · [089c8d analysis](../../../../parts/oomp_project_github_sparkfun_raspi_robot_raspi_robot_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_lm2940_sparkfun_spar_089c8d`
<!-- block-examples:end -->

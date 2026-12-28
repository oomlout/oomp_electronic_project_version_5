<!-- block-examples:start -->
# Magnetic sensor · MAG31101:1 · Example 1

[functional_block_sensor_magnetic_mag3110](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_904c9d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [MAG3110 Breakout · 904c9d](../../../oomp_project_github_sparkfun_mag3110_breakout_board_mag3110_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=904c9d&block=B2) | layout_001 | U1, C3, C5, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 904c9d B2">](circuit.svg)

Diagram from 904c9d · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 904c9d | U1 · VDDIO | Local bypass · C3 0.1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=904c9d&block=B2) |
| 904c9d | U1 · VDD | Local bypass · C4 1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=904c9d&block=B2) |
| 904c9d | U1 · VDD | Local bypass · C5 0.1uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=904c9d&block=B2) |

## Components

MAG31101:1, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [904c9d analysis](../../../../parts/oomp_project_github_sparkfun_mag3110_breakout_board_mag3110_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_magnetic_mag3110_sparkfun_spar_904c9d`
<!-- block-examples:end -->

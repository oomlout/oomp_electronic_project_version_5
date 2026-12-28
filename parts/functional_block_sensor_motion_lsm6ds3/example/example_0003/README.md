<!-- block-examples:start -->
# Motion sensor · LSM6DS3 · Example 3

[functional_block_sensor_motion_lsm6ds3](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_6b6528

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [LSM6 DS3 Breakout · 6b6528](../../../oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B2) | layout_001 | U2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 6b6528 B2">](circuit.svg)

Diagram from 6b6528 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 6b6528 | U2 · VDD | Local bypass · C3 0.1uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B2) |
| 6b6528 | U2 · VDDIO | Local bypass · C4 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528&block=B2) |

## Components

LSM6DS3, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [6b6528 analysis](../../../../parts/oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm6ds3_sparkfun_spar_6b6528`
<!-- block-examples:end -->

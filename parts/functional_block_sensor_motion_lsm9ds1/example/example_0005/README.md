<!-- block-examples:start -->
# Motion sensor · LSM9DS1 · Example 5

[functional_block_sensor_motion_lsm9ds1](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f3dc3c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun LSM9 DS1 Breakout · f3dc3c](../../../oomp_project_github_sparkfun_lsm9_ds1_breakout_spark_fun_lsm9_ds1_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3dc3c&block=B2) | layout_001 | U1, C2, C3, C4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f3dc3c B2">](circuit.svg)

Diagram from f3dc3c · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f3dc3c | U1 · VDDIO | Local bypass · C2 0.1uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3dc3c&block=B2) |
| f3dc3c | U1 · VDD | Local bypass · C3 0.1uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3dc3c&block=B2) |
| f3dc3c | U1 · VDDIO | Local bypass · C4 10uF · VDD to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f3dc3c&block=B2) |

## Components

LSM9DS1, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [f3dc3c analysis](../../../../parts/oomp_project_github_sparkfun_lsm9_ds1_breakout_spark_fun_lsm9_ds1_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm9ds1_sparkfun_spar_f3dc3c`
<!-- block-examples:end -->

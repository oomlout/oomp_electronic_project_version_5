<!-- block-examples:start -->
# Motion sensor · LSM6DSOX · Example 6

[functional_block_sensor_motion_lsm6dsox](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_f97338

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun XRP Controller · f97338](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/README.md#inside-the-board) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f97338&block=B15) | layout_001 | U6, C29 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on f97338 B15">](circuit.svg)

Diagram from f97338 · B15. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| f97338 | U6 · VDDIO | Local bypass · C29 0.1uF · 3.3V to GND | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f97338&block=B15) |
| f97338 | U6 · VDD | Local bypass · C30 0.1uF · 3.3V to GND (inferred, 1.39 mm) | [B111](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f97338&block=B111) |

## Components

LSM6DSOX, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [f97338 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_xrp_controller_spark_fun_xrp_controller_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm6dsox_sparkfun_spar_f97338`
<!-- block-examples:end -->

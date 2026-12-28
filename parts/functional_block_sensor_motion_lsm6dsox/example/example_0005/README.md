<!-- block-examples:start -->
# Motion sensor · LSM6DSOX · Example 5

[functional_block_sensor_motion_lsm6dsox](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b51eec

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [XRP Controller Beta · b51eec](../../../oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b51eec&block=B7) | layout_001 | U4, C4, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b51eec B7">](circuit.svg)

Diagram from b51eec · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b51eec | U4 · VDDIO | Local bypass · C4 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b51eec&block=B7) |
| b51eec | U4 · VDD | Local bypass · C6 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b51eec&block=B7) |

## Components

LSM6DSOX, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [b51eec analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_xrp_controller_xrp_controller_beta_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_lsm6dsox_sparkfun_spar_b51eec`
<!-- block-examples:end -->

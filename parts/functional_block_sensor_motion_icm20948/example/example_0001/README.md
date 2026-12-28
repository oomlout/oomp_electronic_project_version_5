<!-- block-examples:start -->
# Motion sensor · 9DoF IMU · Example 1

[functional_block_sensor_motion_icm20948](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_02bc7c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Watershed Monitor · 02bc7c](../../../oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/README.md#inside-the-board) | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B14) | layout_001 | U6, C11, C12 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 02bc7c B14">](circuit.svg)

Diagram from 02bc7c · B14. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 02bc7c | U6 · VDD | Local bypass · C11 0.1uF · 1.8V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B14) |
| 02bc7c | U6 · VDDIO | Local bypass · C12 0.1uF · 1.8V to GND | [B14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=02bc7c&block=B14) |

## Components

9DoF IMU, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [02bc7c analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_watershed_monitor_spark_fun_watershed_monitor_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_icm20948_sparkfun_spar_02bc7c`
<!-- block-examples:end -->

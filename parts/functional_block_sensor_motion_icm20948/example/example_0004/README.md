<!-- block-examples:start -->
# Motion sensor · 9DoF IMU · Example 4

[functional_block_sensor_motion_icm20948](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_d9aa4c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Auto p HAT · d9aa4c](../../../oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9aa4c&block=B11) | layout_001 | U7, C14 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on d9aa4c B11">](circuit.svg)

Diagram from d9aa4c · B11. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| d9aa4c | U7 · VDD | Local bypass · C13 0.1uF · 1.8V to GND (inferred, 1.33 mm) | [B101](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9aa4c&block=B101) |
| d9aa4c | U7 · VDDIO | Local bypass · C14 1.0uF · 1.8V to GND | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d9aa4c&block=B11) |

## Components

9DoF IMU, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [d9aa4c analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_auto_p_hat_spark_fun_auto_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_sensor_motion_icm20948_sparkfun_spar_d9aa4c`
<!-- block-examples:end -->

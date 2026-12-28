<!-- block-examples:start -->
# Linear regulator · AP2112K-3.3V · Example 108

[functional_block_power_supply_linear_regulator_ap2112k](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_7c9cc0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Wireless Joy Stick · 7c9cc0](../../../oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c9cc0&block=B12) | layout_001 | U4, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 7c9cc0 B12">](circuit.svg)

Diagram from 7c9cc0 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 7c9cc0 | U4 · IN | Input bypass · C1 1.0uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c9cc0&block=B12) |
| 7c9cc0 | U4 · OUT | Output bypass · C2 2.2uF · 3.3V to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7c9cc0&block=B12) |

## Components

AP2112K-3.3V, [electronic_capacitor_0805_1_micro_farad](https://oom.lt/electronic_capacitor_0805_1_micro_farad), [electronic_capacitor_0603_2_2_micro_farad](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad)

First listed board · [7c9cc0 analysis](../../../../parts/oomp_project_github_sparkfun_wireless_joystick_spark_fun_wireless_joy_stick_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2112k_sparkfun_spar_7c9cc0`
<!-- block-examples:end -->

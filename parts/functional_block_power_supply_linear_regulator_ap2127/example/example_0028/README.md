<!-- block-examples:start -->
# Linear regulator · AP2127K-1.8V · Example 28

[functional_block_power_supply_linear_regulator_ap2127](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_259aa0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [A111 Pulsed Radar Breakout · 259aa0](../../../oomp_project_github_sparkfun_spark_fun_pulsed_radar_breakout_a111_a111_pulsed_radar_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B2) | layout_001 | U2, C10, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 259aa0 B2">](circuit.svg)

Diagram from 259aa0 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 259aa0 | U2 · IN | Input bypass · C9 1.0uF · VIN to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B2) |
| 259aa0 | U2 · OUT | Output bypass · C10 1.0uF · 1.8V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=259aa0&block=B2) |

## Components

AP2127K-1.8V, [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad)

First listed board · [259aa0 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_pulsed_radar_breakout_a111_a111_pulsed_radar_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_ap2127_sparkfun_spar_259aa0`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Linear regulator · AP7361C-33FGE · Example 55

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_3c01c2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun LTE GNSS Breakout SARA R510 M8 S · 3c01c2](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c01c2&block=B12) | layout_001 | U5, C1, C13, C26 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3c01c2 B12">](circuit.svg)

Diagram from 3c01c2 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3c01c2 | U5 · IN | Input bypass · C1 0.1uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c01c2&block=B12) |
| 3c01c2 | U5 · IN | Input bypass · C13 0.22uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c01c2&block=B12) |
| 3c01c2 | U5 · IN | Input bypass · C26 10uF · VIN to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3c01c2&block=B12) |

## Components

AP7361C-33FGE, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_220_nano_farad](https://oom.lt/electronic_capacitor_0603_220_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [3c01c2 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_3c01c2`
<!-- block-examples:end -->

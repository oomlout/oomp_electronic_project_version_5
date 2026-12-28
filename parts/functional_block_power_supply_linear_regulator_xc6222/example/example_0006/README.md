<!-- block-examples:start -->
# Linear regulator · XC6222B331MR-G · Example 6

[functional_block_power_supply_linear_regulator_xc6222](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_3ccaa4

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Io T Red Board ESP32 · 3ccaa4](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/README.md#inside-the-board) | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ccaa4&block=B13) | layout_001 | U4, C12, C13 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3ccaa4 B13">](circuit.svg)

Diagram from 3ccaa4 · B13. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3ccaa4 | U4 · IN | Input bypass · C12 0.1uF · 5V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ccaa4&block=B13) |
| 3ccaa4 | U4 · OUT | Output bypass · C13 0.1uF · 3.3V to GND | [B13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3ccaa4&block=B13) |

## Components

XC6222B331MR-G, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [3ccaa4 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_xc6222_sparkfun_spar_3ccaa4`
<!-- block-examples:end -->

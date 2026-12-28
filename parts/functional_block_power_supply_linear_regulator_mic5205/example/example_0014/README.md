<!-- block-examples:start -->
# Linear regulator · V_REG_MIC52055V · Example 14

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_8abfba

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun TLC5940 Breakout · 8abfba](../../../oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B2) | layout_001 | U2, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8abfba B2">](circuit.svg)

Diagram from 8abfba · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8abfba | U2 · IN | Input bypass · C2 10uF · VCC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B2) |
| 8abfba | U2 · OUT | Output bypass · C1 10uF · 5V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8abfba&block=B2) |

## Components

V_REG_MIC52055V, 10uF, 10uF

First listed board · [8abfba analysis](../../../../parts/oomp_project_github_sparkfun_led_driver_breakout_tlc5940_spark_fun_tlc5940_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_8abfba`
<!-- block-examples:end -->

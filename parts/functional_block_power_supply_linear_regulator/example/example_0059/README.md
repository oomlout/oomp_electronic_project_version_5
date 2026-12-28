<!-- block-examples:start -->
# Linear regulator · 3.3V · Example 59

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_40cc16

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Tranceiver Breakout n RF24 L01 · 40cc16](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_spark_fun_tranceiver_breakout_n_rf24_l01_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40cc16&block=B3) | layout_001 | U2, C8, C10, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 40cc16 B3">](circuit.svg)

Diagram from 40cc16 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 40cc16 | U2 · OUT | Output bypass · C10 10uF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40cc16&block=B3) |
| 40cc16 | U2 · OUT | Output bypass · C8 10nF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40cc16&block=B3) |
| 40cc16 | U2 · OUT | Output bypass · C9 1nF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40cc16&block=B3) |

## Components

3.3V, [electronic_capacitor_0402_10_nano_farad](https://oom.lt/electronic_capacitor_0402_10_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_0402_1_nano_farad](https://oom.lt/electronic_capacitor_0402_1_nano_farad)

First listed board · [40cc16 analysis](../../../../parts/oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_spark_fun_tranceiver_breakout_n_rf24_l01_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_40cc16`
<!-- block-examples:end -->

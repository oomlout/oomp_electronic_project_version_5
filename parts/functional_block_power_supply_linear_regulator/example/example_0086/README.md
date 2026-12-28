<!-- block-examples:start -->
# Linear regulator · V_REG_LDOSMD · Example 86

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_81b635

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Transceiver Breakout RPSMA · 81b635](../../../oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_rp_sma_spark_fun_transceiver_breakout_rpsma_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=81b635&block=B3) | layout_001 | U2, C8, C9 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 81b635 B3">](circuit.svg)

Diagram from 81b635 · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 81b635 | U2 · OUT | Output bypass · C8 10nF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=81b635&block=B3) |
| 81b635 | U2 · OUT | Output bypass · C9 1nF · VCC to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=81b635&block=B3) |

## Components

V_REG_LDOSMD, [electronic_capacitor_0402_10_nano_farad](https://oom.lt/electronic_capacitor_0402_10_nano_farad), [electronic_capacitor_0402_1_nano_farad](https://oom.lt/electronic_capacitor_0402_1_nano_farad)

First listed board · [81b635 analysis](../../../../parts/oomp_project_github_sparkfun_transceiver_breakout_n_rf24_l01_rp_sma_spark_fun_transceiver_breakout_rpsma_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_81b635`
<!-- block-examples:end -->

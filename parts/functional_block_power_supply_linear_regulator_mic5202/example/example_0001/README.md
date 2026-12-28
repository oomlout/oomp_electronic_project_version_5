<!-- block-examples:start -->
# Linear regulator · MIC5202-3.3V · Example 1

[functional_block_power_supply_linear_regulator_mic5202](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_87cf11

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun RFM22 SHield · 87cf11](../../../oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B2) | layout_001 | U1, C2, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 87cf11 B2">](circuit.svg)

Diagram from 87cf11 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 87cf11 | U1 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B2) |
| 87cf11 | U1 · OUT | Output bypass · C2 0.1uF · 3.3V to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=87cf11&block=B2) |

## Components

MIC5202-3.3V, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [87cf11 analysis](../../../../parts/oomp_project_github_sparkfun_rfm22_shield_434_mhz_spark_fun_rfm22_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5202_sparkfun_spar_87cf11`
<!-- block-examples:end -->

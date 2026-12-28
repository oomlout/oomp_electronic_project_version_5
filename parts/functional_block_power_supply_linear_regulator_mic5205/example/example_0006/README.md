<!-- block-examples:start -->
# Linear regulator · 3.3V MIC5205 · Example 6

[functional_block_power_supply_linear_regulator_mic5205](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_51fca1

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [OpenLog · 51fca1](../../../oomp_project_github_sparkfun_open_log_openlog_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=51fca1&block=B5) | layout_001 | U2, C4, C1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 51fca1 B5">](circuit.svg)

Diagram from 51fca1 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 51fca1 | U2 · OUT | Output bypass · C1 10uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=51fca1&block=B5) |
| 51fca1 | U2 · OUT | Output bypass · C4 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=51fca1&block=B5) |

## Components

3.3V MIC5205, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad)

First listed board · [51fca1 analysis](../../../../parts/oomp_project_github_sparkfun_open_log_openlog_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5205_sparkfun_spar_51fca1`
<!-- block-examples:end -->

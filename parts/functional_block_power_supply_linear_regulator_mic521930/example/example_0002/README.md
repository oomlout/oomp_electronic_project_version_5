<!-- block-examples:start -->
# Linear regulator · MIC5219-3.0 · Example 2

[functional_block_power_supply_linear_regulator_mic521930](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_501c71_b2

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Sat Uplink · 501c71](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/README.md#inside-the-board) | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B2) | layout_001 | U7, C16, C15, C14, C13 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 501c71 B2">](circuit.svg)

Diagram from 501c71 · B2. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 501c71 | U7 · OUT | Output bypass · C13 1uF · 3V-PIC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B2) |
| 501c71 | U7 · OUT | Output bypass · C14 10uF · 3V-PIC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B2) |
| 501c71 | U7 · OUT | Output bypass · C15 0.1uF · 3V-PIC to GND | [B2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B2) |

## Components

MIC5219-3.0, [electronic_capacitor_0402_470_nano_farad](https://oom.lt/electronic_capacitor_0402_470_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [501c71 analysis](../../../../parts/oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic521930_sparkfun_spar_501c71_b2`
<!-- block-examples:end -->

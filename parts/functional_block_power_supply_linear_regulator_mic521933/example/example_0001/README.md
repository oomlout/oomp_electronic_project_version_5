<!-- block-examples:start -->
# Linear regulator · MIC5219-3.3 · Example 1

[functional_block_power_supply_linear_regulator_mic521933](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_501c71

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Sat Uplink · 501c71](../../../oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B7) | layout_001 | U1, C4, C1, C2, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 501c71 B7">](circuit.svg)

Diagram from 501c71 · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 501c71 | U1 · IN | Input bypass · C1 10uF · 5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B7) |
| 501c71 | U1 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B7) |
| 501c71 | U1 · OUT | Output bypass · C3 1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B7) |
| 501c71 | U1 · OUT | Output bypass · C4 0.1uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=501c71&block=B7) |

## Components

MIC5219-3.3, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [501c71 analysis](../../../../parts/oomp_project_github_sparkfun_run_spot_run_sat_uplink_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic521933_sparkfun_spar_501c71`
<!-- block-examples:end -->

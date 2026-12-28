<!-- block-examples:start -->
# Linear regulator · MIC5225-3.3 · Example 7

[functional_block_power_supply_linear_regulator_mic5225](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_20dabe

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SMT Datalogger Shield Rev B · 20dabe](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=20dabe&block=B6) | layout_001 | U3, C5, C6, C8 | proposed |
| [SMT Datalogger Shield Rev C · 74b4f3](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_c_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=74b4f3&block=B6) | layout_001 | U3, C5, C6, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 20dabe B6">](circuit.svg)

Diagram from 20dabe · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 20dabe | U3 · IN | Input bypass · C5 0.1uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=20dabe&block=B6) |
| 20dabe | U3 · IN | Input bypass · C6 10uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=20dabe&block=B6) |
| 20dabe | U3 · OUT | Output bypass · C8 10uF · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=20dabe&block=B6) |
| 74b4f3 | U3 · IN | Input bypass · C5 0.1uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=74b4f3&block=B6) |
| 74b4f3 | U3 · IN | Input bypass · C6 10uF · +5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=74b4f3&block=B6) |
| 74b4f3 | U3 · OUT | Output bypass · C8 10uF · +3V3 to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=74b4f3&block=B6) |

## Components

MIC5225-3.3, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [20dabe analysis](../../../../parts/oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic5225_adafruit_adaf_20dabe`
<!-- block-examples:end -->

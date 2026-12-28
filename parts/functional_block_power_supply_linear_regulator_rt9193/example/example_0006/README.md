<!-- block-examples:start -->
# Linear regulator · RT9193-33 · Example 6

[functional_block_power_supply_linear_regulator_rt9193](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_e3337b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [SMT Datalogger Shield · e3337b](../../../oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e3337b&block=B7) | layout_001 | U3, C5, C6, C8 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e3337b B7">](circuit.svg)

Diagram from e3337b · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e3337b | U3 · IN | Input bypass · C5 0.1uF · +5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e3337b&block=B7) |
| e3337b | U3 · IN | Input bypass · C6 10uF · +5V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e3337b&block=B7) |
| e3337b | U3 · OUT | Output bypass · C8 10uF · +3V3 to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e3337b&block=B7) |

## Components

RT9193-33, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [e3337b analysis](../../../../parts/oomp_project_github_adafruit_data_logger_shield_smt_datalogger_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_rt9193_adafruit_adaf_e3337b`
<!-- block-examples:end -->

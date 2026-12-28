<!-- block-examples:start -->
# Linear regulator · MIC5205-3.3V · Example 5

[functional_block_power_supply_linear_regulator_mic520533](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_605436

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Badger Stick · 605436](../../../oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B6) | layout_001 | U1, C3, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 605436 B6">](circuit.svg)

Diagram from 605436 · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 605436 | U1 · IN | Input bypass · C1 10uF · 5V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B6) |
| 605436 | U1 · OUT | Output bypass · C2 10uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B6) |
| 605436 | U1 · OUT | Output bypass · C3 0.1uF · 3.3V to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=605436&block=B6) |

## Components

MIC5205-3.3V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF, 10uF

First listed board · [605436 analysis](../../../../parts/oomp_project_github_sparkfun_badger_stick_spark_fun_badger_stick_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_mic520533_sparkfun_spar_605436`
<!-- block-examples:end -->

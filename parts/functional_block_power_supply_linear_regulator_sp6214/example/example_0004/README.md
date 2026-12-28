<!-- block-examples:start -->
# Linear regulator · 1.8V · Example 4

[functional_block_power_supply_linear_regulator_sp6214](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_4eaf0d

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun MP3 Shield · 4eaf0d](../../../oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4eaf0d&block=B7) | layout_001 | U4, C2, C1, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4eaf0d B7">](circuit.svg)

Diagram from 4eaf0d · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4eaf0d | U4 · IN | Input bypass · C6 10uF · 3.3V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4eaf0d&block=B7) |
| 4eaf0d | U4 · OUT | Output bypass · C1 10uF · 1.8V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4eaf0d&block=B7) |
| 4eaf0d | U4 · OUT | Output bypass · C2 0.1uF · 1.8V to GND | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4eaf0d&block=B7) |

## Components

1.8V, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), 10uF, 10uF

First listed board · [4eaf0d analysis](../../../../parts/oomp_project_github_sparkfun_mp3_player_shield_spark_fun_mp3_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sp6214_sparkfun_spar_4eaf0d`
<!-- block-examples:end -->

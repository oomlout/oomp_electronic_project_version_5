<!-- block-examples:start -->
# Linear regulator · 1.8V · Example 44

[functional_block_power_supply_linear_regulator](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_1b296c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Music Instrument Shield · 1b296c](../../../oomp_project_github_sparkfun_music_instrument_shield_spark_fun_music_instrument_shield_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B3) | layout_001 | U4, C2, C1, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 1b296c B3">](circuit.svg)

Diagram from 1b296c · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 1b296c | U4 · IN | Input bypass · C6 10uF · 3.3V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B3) |
| 1b296c | U4 · OUT | Output bypass · C1 10uF · 1.8V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B3) |
| 1b296c | U4 · OUT | Output bypass · C2 0.1uF · 1.8V to GND | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1b296c&block=B3) |

## Components

1.8V, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [1b296c analysis](../../../../parts/oomp_project_github_sparkfun_music_instrument_shield_spark_fun_music_instrument_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_power_supply_linear_regulator_sparkfun_spar_1b296c`
<!-- block-examples:end -->

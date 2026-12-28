<!-- block-examples:start -->
# Amplifier · MAX98357A · Example 44

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_56df63

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun I2 S Audio Breakout · 56df63](../../../oomp_project_github_sparkfun_i2_s_audio_breakout_spark_fun_i2_s_audio_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=56df63&block=B1) | layout_001 | IC1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 56df63 B1">](circuit.svg)

Diagram from 56df63 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 56df63 | IC1 · VDD | Local bypass · C1 10uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=56df63&block=B1) |
| 56df63 | IC1 · VDD | Local bypass · C2 0.1uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=56df63&block=B1) |

## Components

MAX98357A, [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad)

First listed board · [56df63 analysis](../../../../parts/oomp_project_github_sparkfun_i2_s_audio_breakout_spark_fun_i2_s_audio_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_sparkfun_spar_56df63`
<!-- block-examples:end -->

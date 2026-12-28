<!-- block-examples:start -->
# Amplifier · TPA2016D2 · Example 42

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_3bd3a0

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Qwiic Speaker Amp · 3bd3a0](../../../oomp_project_github_sparkfun_spark_fun_qwiic_speaker_amp_spark_fun_qwiic_speaker_amp_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B1) | layout_001 | U6, R1, C4, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 3bd3a0 B1">](circuit.svg)

Diagram from 3bd3a0 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 3bd3a0 | U6 · AVDD | Local bypass · C15 1.0uF · VCC to GND (inferred, 2.74 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B17) |
| 3bd3a0 | U6 · AVDD | Local bypass · C16 0.1uF · VCC to GND (inferred, 1.76 mm) | [B15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B15) |
| 3bd3a0 | U6 · AVDD | Local bypass · C2 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3bd3a0&block=B1) |

## Components

TPA2016D2, [electronic_resistor_0402_100000_ohm](https://oom.lt/electronic_resistor_0402_100000_ohm), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad)

First listed board · [3bd3a0 analysis](../../../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_speaker_amp_spark_fun_qwiic_speaker_amp_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_sparkfun_spar_3bd3a0`
<!-- block-examples:end -->

<!-- block-examples:start -->
# Amplifier · MAX98357A · Example 12

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_59bf70

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit MAX98357 Breakout · 59bf70](../../../oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59bf70&block=B1) | layout_001 | U1, C1, C2, R1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 59bf70 B1">](circuit.svg)

Diagram from 59bf70 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 59bf70 | U1 · VDD | Local bypass · C1 0.1uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59bf70&block=B1) |
| 59bf70 | U1 · VDD | Local bypass · C2 10uF · VDD to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59bf70&block=B1) |

## Components

MAX98357A, [electronic_capacitor_0805_100_nano_farad](https://oom.lt/electronic_capacitor_0805_100_nano_farad), [electronic_capacitor_0805_10_micro_farad](https://oom.lt/electronic_capacitor_0805_10_micro_farad), [electronic_resistor_0805_1000000_ohm](https://oom.lt/electronic_resistor_0805_1000000_ohm)

First listed board · [59bf70 analysis](../../../../parts/oomp_project_github_adafruit_adafruit_max98357_i2_s_amp_breakout_adafruit_max98357_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_adafruit_adaf_59bf70`
<!-- block-examples:end -->

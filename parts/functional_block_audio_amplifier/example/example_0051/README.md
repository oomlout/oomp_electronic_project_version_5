<!-- block-examples:start -->
# Amplifier · TPA2005D1DRB · Example 51

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_b7aa94

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spark Fun Mono Audio Amp TPA2005 D1 · b7aa94](../../../oomp_project_github_sparkfun_mono_audio_amp_breakout_tpa2005_d1_spark_fun_mono_audio_amp_tpa2005_d1_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7aa94&block=B1) | layout_001 | U1, C4, C3, R1, R2, R1A0, R2A0, SJ1, C1, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on b7aa94 B1">](circuit.svg)

Diagram from b7aa94 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| b7aa94 | U1 · VDD | Local bypass · C1 1uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7aa94&block=B1) |
| b7aa94 | U1 · VDD | Local bypass · C2 10uF · VCC to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7aa94&block=B1) |

## Components

TPA2005D1DRB, [electronic_capacitor_1206_1_micro_farad](https://oom.lt/electronic_capacitor_1206_1_micro_farad), [electronic_capacitor_1206_1_micro_farad](https://oom.lt/electronic_capacitor_1206_1_micro_farad), [electronic_resistor_0603_150000_ohm](https://oom.lt/electronic_resistor_0603_150000_ohm), [electronic_resistor_0603_150000_ohm](https://oom.lt/electronic_resistor_0603_150000_ohm), DNP, DNP, SOLDERJUMPERNC2, [electronic_capacitor_1206_1_micro_farad](https://oom.lt/electronic_capacitor_1206_1_micro_farad), [electronic_capacitor_1206_10_micro_farad](https://oom.lt/electronic_capacitor_1206_10_micro_farad)

First listed board · [b7aa94 analysis](../../../../parts/oomp_project_github_sparkfun_mono_audio_amp_breakout_tpa2005_d1_spark_fun_mono_audio_amp_tpa2005_d1_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_sparkfun_spar_b7aa94`
<!-- block-examples:end -->

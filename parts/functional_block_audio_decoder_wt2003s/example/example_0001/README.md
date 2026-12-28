<!-- block-examples:start -->
# Decoder · WT2003S · Example 1

[functional_block_audio_decoder_wt2003s](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_ea41bb

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Qwiic MP3 Trigger · ea41bb](../../../oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B1) | layout_001 | U2, C1, C9, R1, R4, R10 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on ea41bb B1">](circuit.svg)

Diagram from ea41bb · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| ea41bb | U2 · VDDIO | Local bypass · C1 10uF · VCCIO to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B1) |
| ea41bb | U2 · VDDIO | Local bypass · C9 1.0uF · VCCIO to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ea41bb&block=B1) |

## Components

WT2003S, [electronic_capacitor_0603_10_micro_farad](https://oom.lt/electronic_capacitor_0603_10_micro_farad), [electronic_capacitor_0603_1_micro_farad](https://oom.lt/electronic_capacitor_0603_1_micro_farad), [electronic_resistor_0603_10000_ohm](https://oom.lt/electronic_resistor_0603_10000_ohm), [electronic_resistor_0603_2200_ohm](https://oom.lt/electronic_resistor_0603_2200_ohm), [electronic_resistor_0603_10000_ohm](https://oom.lt/electronic_resistor_0603_10000_ohm)

First listed board · [ea41bb analysis](../../../../parts/oomp_project_github_sparkfun_qwiic_mp3_trigger_qwiic_mp3_trigger_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_decoder_wt2003s_sparkfun_spar_ea41bb`
<!-- block-examples:end -->

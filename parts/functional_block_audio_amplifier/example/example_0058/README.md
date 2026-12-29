<!-- block-examples:start -->
# HT8693 amplifier · AMP_HT8693 · Example 58

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · akita11 / akit_4a17f9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [AudioAmpUNIT · 4a17f9](../../../oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/README.md#inside-the-board) | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4a17f9&block=B1) | layout_001 | U1, C1, C2, C3, C4, R2, R3, R4, JP1 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 4a17f9 B1">](circuit.svg)

Diagram from 4a17f9 · B1. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 4a17f9 | U1 · VDD | Local bypass · C1 100u · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4a17f9&block=B1) |
| 4a17f9 | U1 · VDD | Local bypass · C2 0.1u · +5V to GND | [B1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4a17f9&block=B1) |

## Components

AMP_HT8693, 100u, [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_capacitor_0603_100_nano_farad](https://oom.lt/electronic_capacitor_0603_100_nano_farad), [electronic_resistor_0603_56000_ohm](https://oom.lt/electronic_resistor_0603_56000_ohm), [electronic_resistor_0603_56000_ohm](https://oom.lt/electronic_resistor_0603_56000_ohm), [electronic_resistor_0603_30000_ohm](https://oom.lt/electronic_resistor_0603_30000_ohm), SolderJumper_3_Bridged12

First listed board · [4a17f9 analysis](../../../../parts/oomp_project_github_akita11_audio_amp_unit_audio_amp_unit_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_akita11_akit_4a17f9`
<!-- block-examples:end -->

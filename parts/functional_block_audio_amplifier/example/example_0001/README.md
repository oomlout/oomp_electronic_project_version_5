<!-- block-examples:start -->
# Amplifier · MAX98357A · Example 1

[functional_block_audio_amplifier](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · adafruit / adaf_0b993b

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Adafruit E Ink Bonnet for Raspberry Pi · 0b993b](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/README.md#inside-the-board) | [B3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B3) | layout_001 | U1, R4, GAIN0 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 0b993b B3">](circuit.svg)

Diagram from 0b993b · B3. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 0b993b | U1 · VDD | Local bypass · C1 0.1uF · +5V to GND (inferred, 1.54 mm) | [B17](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B17) |
| 0b993b | U1 · VDD | Local bypass · C2 10uF · +5V to GND (inferred, 2.64 mm) | [B18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0b993b&block=B18) |

## Components

MAX98357A, [electronic_resistor_0603_1000000_ohm](https://oom.lt/electronic_resistor_0603_1000000_ohm), SOLDERJUMPERCLOSED

First listed board · [0b993b analysis](../../../../parts/oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_audio_amplifier_adafruit_adaf_0b993b`
<!-- block-examples:end -->

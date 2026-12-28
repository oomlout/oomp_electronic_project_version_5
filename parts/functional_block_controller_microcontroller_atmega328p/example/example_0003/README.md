<!-- block-examples:start -->
# Microcontroller · ATMEGA328P · Example 3

[functional_block_controller_microcontroller_atmega328p](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_5cf2a6

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [EL Sequencer · 5cf2a6](../../../oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/README.md#inside-the-board) | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B12) | layout_001 | U3, C4, C6 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 5cf2a6 B12">](circuit.svg)

Diagram from 5cf2a6 · B12. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 5cf2a6 | U3 · VCC | Local bypass · C4 0.1uF · VCC to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B12) |
| 5cf2a6 | U3 · AVCC | Local bypass · C6 0.1uF · VCC to GND | [B12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5cf2a6&block=B12) |

## Components

ATMEGA328P, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad)

First listed board · [5cf2a6 analysis](../../../../parts/oomp_project_github_sparkfun_el_sequencer_el_sequencer_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328p_sparkfun_spar_5cf2a6`
<!-- block-examples:end -->

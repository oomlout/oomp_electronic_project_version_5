<!-- block-examples:start -->
# Microcontroller · ATMEGA328 · Example 11

[functional_block_controller_microcontroller_atmega328](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_079796

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lily Pad Arduino Simple Snap · 079796](../../../oomp_project_github_sparkfun_lily_pad_arduino_simple_snap_lily_pad_arduino_simple_snap_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B5) | [layout_001](layout_001/README.md) | U1, C1, C3 | proposed |
| [Lily Pad Simple · 292920](../../../oomp_project_github_sparkfun_lily_pad_arduino_simple_lily_pad_simple_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B6) | [layout_002](layout_002/README.md) | U1, C1, C3 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 079796 B5">](circuit.svg)

Diagram from 079796 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 079796 | U1 · AVCC | Local bypass · C1 0.1uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B5) |
| 079796 | U1 · VCC | Local bypass · C3 1.0uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=079796&block=B5) |
| 292920 | U1 · AVCC | Local bypass · C1 0.1uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B6) |
| 292920 | U1 · VCC | Local bypass · C3 1.0uF · VCC to GND | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=292920&block=B6) |

## Components

ATMEGA328, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [079796 analysis](../../../../parts/oomp_project_github_sparkfun_lily_pad_arduino_simple_snap_lily_pad_arduino_simple_snap_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega328_sparkfun_spar_079796`
<!-- block-examples:end -->

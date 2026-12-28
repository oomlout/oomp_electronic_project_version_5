<!-- block-examples:start -->
# Microcontroller · 32U4 · Example 10

[functional_block_controller_microcontroller_atmega32u4](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_30d43c

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Lily Pad Proto Snap Plus · 30d43c](../../../oomp_project_github_sparkfun_lily_pad_proto_snap_plus_lily_pad_proto_snap_plus_current/README.md#inside-the-board) | [B22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30d43c&block=B22) | layout_001 | U5, C2, C3, C5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 30d43c B22">](circuit.svg)

Diagram from 30d43c · B22. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 30d43c | U5 · VCC | Local bypass · C2 0.1uF · 3.3V to GND | [B22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30d43c&block=B22) |
| 30d43c | U5 · VCC | Local bypass · C3 0.1uF · 3.3V to GND | [B22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30d43c&block=B22) |
| 30d43c | U5 · AVCC | Local bypass · C4 0.1uF · 3.3V to GND (inferred, 2.07 mm) | [B43](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30d43c&block=B43) |
| 30d43c | U5 · AVCC | Local bypass · C5 1.0uF · 3.3V to GND | [B22](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=30d43c&block=B22) |

## Components

32U4, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [30d43c analysis](../../../../parts/oomp_project_github_sparkfun_lily_pad_proto_snap_plus_lily_pad_proto_snap_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_atmega32u4_sparkfun_spar_30d43c`
<!-- block-examples:end -->

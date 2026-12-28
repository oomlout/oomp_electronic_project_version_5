<!-- block-examples:start -->
# Microcontroller · CY8C4146LQI-S422 · Example 2

[functional_block_controller_microcontroller_cy8c4146](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_cfd3a9

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Motion Board · cfd3a9](../../../oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/README.md#inside-the-board) | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B5) | layout_001 | U1, C3, C4, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on cfd3a9 B5">](circuit.svg)

Diagram from cfd3a9 · B5. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| cfd3a9 | U1 · VDD | Local bypass · C2 1.0uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B5) |
| cfd3a9 | U1 · VDD | Local bypass · C3 0.1uF · 3.3V to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B5) |
| cfd3a9 | U1 · VCCD | Local bypass · C4 0.1uF · VCC to GND | [B5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B5) |

## Components

CY8C4146LQI-S422, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [cfd3a9 analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_cy8c4146_sparkfun_spar_cfd3a9`
<!-- block-examples:end -->

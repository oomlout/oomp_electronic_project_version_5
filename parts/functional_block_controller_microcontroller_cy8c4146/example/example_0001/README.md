<!-- block-examples:start -->
# Microcontroller · CY8C4146LQI-S422 · Example 1

[functional_block_controller_microcontroller_cy8c4146](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_8e354e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Button Board · 8e354e](../../../oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/README.md#inside-the-board) | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e354e&block=B4) | layout_001 | U1, C3, C4, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8e354e B4">](circuit.svg)

Diagram from 8e354e · B4. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8e354e | U1 · VDD | Local bypass · C2 1.0uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e354e&block=B4) |
| 8e354e | U1 · VDD | Local bypass · C3 0.1uF · 3.3V to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e354e&block=B4) |
| 8e354e | U1 · VCCD | Local bypass · C4 0.1uF · VCC to GND | [B4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e354e&block=B4) |

## Components

CY8C4146LQI-S422, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [8e354e analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_cy8c4146_sparkfun_spar_8e354e`
<!-- block-examples:end -->

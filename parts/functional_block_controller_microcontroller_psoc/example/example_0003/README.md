<!-- block-examples:start -->
# Microcontroller · CY8C4146LQI-S422 · Example 3

[functional_block_controller_microcontroller_psoc](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_e46747

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Audio Output Board · e46747](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B10) | layout_001 | U1, C3, C4, C9, C2 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on e46747 B10">](circuit.svg)

Diagram from e46747 · B10. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| e46747 | U1 · VDD | Local bypass · C2 1.0uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B10) |
| e46747 | U1 · VDD | Local bypass · C3 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B10) |
| e46747 | U1 · VCCD | Local bypass · C4 0.1uF · VCC to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B10) |
| e46747 | U1 · VDD | Local bypass · C9 0.1uF · 3.3V to GND | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e46747&block=B10) |

## Components

CY8C4146LQI-S422, [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_100_nano_farad](https://oom.lt/electronic_capacitor_0402_100_nano_farad), [electronic_capacitor_0402_1_micro_farad](https://oom.lt/electronic_capacitor_0402_1_micro_farad)

First listed board · [e46747 analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_controller_microcontroller_psoc_sparkfun_spar_e46747`
<!-- block-examples:end -->

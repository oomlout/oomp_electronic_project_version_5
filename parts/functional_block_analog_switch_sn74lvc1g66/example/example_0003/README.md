<!-- block-examples:start -->
# Switch · SN74LVC1G66 · Example 3

[functional_block_analog_switch_sn74lvc1g66](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_8e354e

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Button Board · 8e354e](../../../oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/README.md#inside-the-board) | [B6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e354e&block=B6) | [layout_001](layout_001/README.md) | U4 | proposed |
| [Spectacle LED Control Board · d4099b](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/README.md#inside-the-board) | [B8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b&block=B8) | [layout_002](layout_002/README.md) | U4 | proposed |
| [Spectacle Motion Board · cfd3a9](../../../oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/README.md#inside-the-board) | [B10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B10) | [layout_002](layout_002/README.md) | U4 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8e354e B6">](circuit.svg)

Diagram from 8e354e · B6. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8e354e | U4 · VCC | Local bypass · C9 0.1uF · VIN to GND (inferred, 1.64 mm) | [B31](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e354e&block=B31) |
| d4099b | U4 · VCC | Local bypass · C9 0.1uF · VIN to GND (inferred, 1.35 mm) | [B21](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b&block=B21) |
| cfd3a9 | U4 · VCC | Local bypass · C9 0.1uF · VIN to GND (inferred, 2.54 mm) | [B24](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B24) |

## Components

SN74LVC1G66

First listed board · [8e354e analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_switch_sn74lvc1g66_sparkfun_spar_8e354e`
<!-- block-examples:end -->

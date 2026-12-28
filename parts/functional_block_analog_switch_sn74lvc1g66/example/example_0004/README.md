<!-- block-examples:start -->
# Switch · SN74LVC1G66 · Example 4

[functional_block_analog_switch_sn74lvc1g66](../../README.md) · [All examples](../README.md) · [Evidence](working.yaml)

Source · sparkfun / spar_8e354e_b7

| Board | Block | Layout | References | Review |
|---|---|---|---|---|
| [Spectacle Button Board · 8e354e](../../../oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/README.md#inside-the-board) | [B7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e354e&block=B7) | [layout_001](layout_001/README.md) | U5 | proposed |
| [Spectacle LED Control Board · d4099b](../../../oomp_project_github_sparkfun_spectacle_led_output_board_spectacle_led_control_board_current/README.md#inside-the-board) | [B9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b&block=B9) | [layout_002](layout_002/README.md) | U5 | proposed |
| [Spectacle Motion Board · cfd3a9](../../../oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/README.md#inside-the-board) | [B11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B11) | [layout_002](layout_002/README.md) | U5 | proposed |

## Bypass capacitors

[<img src="circuit.svg" width="540" alt="Circuit on 8e354e B7">](circuit.svg)

Diagram from 8e354e · B7. [Bypass family](../../../functional_block_power_supply_bypass/README.md). Inferred pairings use rail and pad proximity. Original block assignments are preserved.

| Board | Owner and pin | Connection | Source block |
|---|---|---|---|
| 8e354e | U5 · VCC | Local bypass · C10 0.1uF · VIN to GND (inferred, 1.63 mm) | [B30](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8e354e&block=B30) |
| d4099b | U5 · VCC | Local bypass · C10 0.1uF · VIN to GND (inferred, 1.50 mm) | [B19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d4099b&block=B19) |
| cfd3a9 | U5 · VCC | Local bypass · C10 0.1uF · VIN to GND (inferred, 2.54 mm) | [B23](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cfd3a9&block=B23) |

## Components

SN74LVC1G66

First listed board · [8e354e analysis](../../../../parts/oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Previous design ID · `functional_block_analog_switch_sn74lvc1g66_sparkfun_spar_8e354e_b7`
<!-- block-examples:end -->

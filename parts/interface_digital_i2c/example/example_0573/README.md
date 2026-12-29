<!-- atlas-category:start -->
# I²C · Spectacle Button Board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0573 · 8e354e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/README.md) · [Board pattern](../../../board_pattern_input_button/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_button_input_board_spectacle_button_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 44.45 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D4 | PESD1CAN | 1 → SCL, 2 → SDA | Signal names on the same device | [B33](../../../functional_block_protection_transient_suppression/example/example_0065/README.md) |
| J17 | AUDIO_JACK_TRRSSMD_RA | RING1 → SDA, RING2 → SCL | Signal names on the same connector | [B8](../../../functional_block_connector_contact/example/example_0335/README.md) |
| J20 | AUDIO_JACK_TRRSSMD_RA | RING1 → SDA_OUT, RING2 → SCL_OUT | Signal names on the same connector | [B9](../../../functional_block_connector_contact/example/example_0344/README.md) |
| U1 | CY8C4146LQI-S422 | 29 → SCL, 30 → SDA | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_cy8c4146/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spectacle Button Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->

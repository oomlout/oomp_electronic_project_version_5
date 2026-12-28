<!-- atlas-category:start -->
# I²C · Spectacle Audio Output Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0914 · e46747

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0044/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_audio_output_board_spectacle_audio_output_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 55.88 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D4 | PESD1CAN | 1 → SCL, 2 → SDA | Signal names on the same device | [B52](../../../functional_block_protection_transient_suppression/example/example_0065/README.md) |
| J4 | AUDIO_JACK_TRRSSMD_RA | RING1 → SDA, RING2 → SCL | Signal names on the same connector | [B5](../../../functional_block_connector_i2c_trrs/example/example_0001/README.md) |
| J5 | AUDIO_JACK_TRRSSMD_RA | RING1 → SDA_OUT, RING2 → SCL_OUT | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_trrs/example/example_0002/README.md) |
| U1 | CY8C4146LQI-S422 | 17 → SCL, 18 → SDA | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_psoc/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spectacle Audio Output Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->

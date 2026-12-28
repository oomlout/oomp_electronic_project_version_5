<!-- atlas-category:start -->
# I²C · Top p HAT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0555 · 8a289e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/README.md) · [Board pattern](../../../board_pattern_shield_display_audio/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_top_p_hat_top_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 85 × 56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0059/README.md) |
| J2 | AVR_SPI_PROG_3X2TESTPOINTS | 3 → SCL, 4 → SDA | Signal names on the same connector | [B36](../../../functional_block_programming_debug_port/example/example_0038/README.md) |
| U1 | Raspberry Pi Header | 3 → SDA, 5 → SCL | Signal names on the same connector | [B19](../../../functional_block_connector_header_raspberry_pi/example/example_0017/README.md) |
| U4 | WM8960 | 17 → SCL, 18 → SDA | Signal names on the same device | [B14](../../../functional_block_audio_codec/example/example_0002/README.md) |
| U5 | ATTINY84 | 7 → SDA, 9 → SCL | Signal names on the same device | [B3](../../../functional_block_controller_microcontroller_attiny84/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Top p HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · Spectacle Director Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0692 · ac050a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md) · [Board pattern](../../../board_pattern_controller_audio/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 55.88 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D2 | PESD1CAN | 1 → SDA, 2 → SCL | Signal names on the same device | [B30](../../../functional_block_protection_transient_suppression/example/example_0078/README.md) |
| J2 | I2C-TRRS | RING1 → SDA, RING2 → SCL | Signal names on the same connector | [B19](../../../functional_block_connector_audio/example/example_0045/README.md) |
| U2 | ATSAMD21G-A | 31 → SDA, 32 → SCL | Signal names on the same device | [B12](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spectacle Director Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->

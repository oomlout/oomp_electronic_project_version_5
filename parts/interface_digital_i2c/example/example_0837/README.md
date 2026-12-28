<!-- atlas-category:start -->
# I²C · Spectacle Motion Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0837 · cfd3a9

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/README.md) · [Board pattern](../../../board_pattern_servo_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 55.88 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D4 | PESD1CAN | 1 → SCL, 2 → SDA | Signal names on the same device | [B26](../../../functional_block_protection_transient_suppression/example/example_0065/README.md) |
| J10 | TRRS_3.5mm | RING1 → SDA_OUT, RING2 → SCL_OUT | Signal names on the same connector | [B12](../../../functional_block_connector_contact/example/example_0402/README.md) |
| J4 | TRRS_3.5mm | RING1 → SDA, RING2 → SCL | Signal names on the same connector | [B13](../../../functional_block_connector_contact/example/example_0403/README.md) |
| U1 | CY8C4146LQI-S422 | 17 → SCL, 18 → SDA | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_cy8c4146/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spectacle Motion Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->

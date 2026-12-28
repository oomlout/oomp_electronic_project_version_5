<!-- atlas-category:start -->
# I²C · Micro Mod Asset Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0986 · f72512

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_asset_tracker_micro_mod_asset_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 76.2 × 76.2 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J12 | I2C_STANDARD_NO_SILK | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0163/README.md) |
| J14 | I2C_STANDARD_NO_SILK | 3 → SARA_SDA, 4 → SARA_SCL | Signal names on the same connector | [B119](../../../functional_block_connector_header/example/example_1675/README.md) |
| J4 | MICROMOD-2222-C | 12 → I2C_SDA, 14 → I2C_SCL | Signal names on the same connector | [B128](../../../functional_block_connector_socket_micromod/example/example_0011/README.md) |
| J7 | QWIIC_RIGHT_ANGLE | 3 → I2C_SDA, 4 → I2C_SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0163/README.md) |
| U1 | SARA-R510M8S | 26 → SARA_SDA_1.8V, 27 → SARA_SCL_1.8V | Signal names on the same device | [B87](../../../functional_block_communication_cellular/example/example_0009/README.md) |
| U4 | MAX17048 | 7 → I2C_SCL, 8 → I2C_SDA | Signal names on the same device | [B86](../../../functional_block_battery_fuel_gauge/example/example_0030/README.md) |
| U7 | PCA9306 | P3 → SARA_SCL_1.8V, P4 → SARA_SDA_1.8V, P5 → SARA_SDA, P6 → SARA_SCL | Signal names on the same device | [B134](../../../functional_block_level_translation_integrated_pca9306/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Micro Mod Asset Tracker](summary.svg)](summary.svg)
<!-- atlas-category:end -->

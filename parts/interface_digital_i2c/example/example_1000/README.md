<!-- atlas-category:start -->
# I²C · UDB5

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1000 · f9d0af

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_udb5_udb5_current/README.md) · [Board pattern](../../../board_pattern_controller_autopilot/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_udb5_udb5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP11 | I2C | 1 → SCL2, 2 → SDA2 | Signal names on the same connector | [B46](../../../functional_block_connector_header/example/example_2990/README.md) |
| U1 | DSPIC33FJ256GP710_ | 56 → SDA1, 57 → SCL1, 58 → SCL2, 59 → SDA2 | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_dspic33/example/example_0001/README.md) |
| U8 | EEPROM-I2CSMD | 5 → SDA1, 6 → SCL1 | Signal names on the same device | [B76](../../../functional_block_memory_eeprom/example/example_0025/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on UDB5](summary.svg)](summary.svg)
<!-- atlas-category:end -->

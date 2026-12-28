<!-- atlas-category:start -->
# I²C · SAMD51 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0671 · a8012a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_thing_plus/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_12SM_SQ_NO_SILK | 11 → SCL, 12 → SDA | Signal names on the same connector | [B21](../../../functional_block_connector_header_thing_plus/example/example_0006/README.md) |
| J3 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0093/README.md) |
| U2 | ATSAMD51J20A-A | 43 → SDA, 44 → SCL | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller_atsamd51j20aa/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SAMD51 Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->

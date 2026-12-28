<!-- atlas-category:start -->
# I²C · Spark Fun Wi Fi Shield DA16200

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0117 · 19650e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_wi_fi_shield_da16200_spark_fun_wi_fi_shield_da16200_current/README.md) · [Board pattern](../../../board_pattern_shield_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wi_fi_shield_da16200_spark_fun_wi_fi_shield_da16200_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| B1 | ARDUINO_UNO_R3_SHIELD | SCL → ARD_SCL, SDA → ARD_SDA | Signal names on the same connector | [B20](../../../functional_block_connector_header_arduino/example/example_0009/README.md) |
| J3 | QWIIC_RA | 3 → ARD_SDA, 4 → ARD_SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0029/README.md) |
| U1 | DA16200MOD | 24 → ARD_SCL, 25 → ARD_SDA | Signal names on the same device | [B10](../../../functional_block_communication_radio/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Wi Fi Shield DA16200](summary.svg)](summary.svg)
<!-- atlas-category:end -->

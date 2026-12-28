<!-- atlas-category:start -->
# I²C · exp Lo Ra BLE Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0078 · 11dbdf

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_thing_plus_exp_lo_ra_ble_exp_lo_ra_ble_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | CONN_12SM_SQ_NO_SILK | 11 → ~{D17/SCL1}, 12 → ~{D16/SDA1} | Signal names on the same connector | [B25](../../../functional_block_connector_header/example/example_1580/README.md) |
| J6 | QWIIC_RA | 3 → D14/QWIIC_SDA, 4 → ~{D15/QWIIC_SCL} | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0021/README.md) |
| U3 | NM180100 | E2 → ~{D16/SDA1}, F1 → ~{D17/SCL1}, G1 → D14/QWIIC_SDA, J5 → ~{D15/QWIIC_SCL} | Signal names on the same device | [B20](../../../functional_block_communication_radio_nm180100/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on exp Lo Ra BLE Thing Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->

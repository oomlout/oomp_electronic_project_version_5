<!-- atlas-category:start -->
# I²C · Spark Fun Artemis Global Tracker

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0548 · 88f851

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/README.md) · [Board pattern](../../../board_pattern_gnss_tracker/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_artemis_global_tracker_spark_fun_artemis_global_tracker_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 63.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | PTH | 3 → ARTEMIS_D9_SDA, 4 → ARTEMIS_D8_SCL | Signal names on the same connector | [B88](../../../functional_block_connector_header/example/example_2249/README.md) |
| QWIIC0 | QWIIC_RA | 3 → ARTEMIS_D40_SDA4, 4 → ARTEMIS_D39_SCL4 | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0120/README.md) |
| U4 | u-blox_ZOE_M8Q-0-10 | 2 → ARTEMIS_D9_SDA, 32 → ARTEMIS_D8_SCL | Signal names on the same device | [B65](../../../functional_block_communication_gnss/example/example_0015/README.md) |
| U6 | MS8607-02BA01 | 7 → ARTEMIS_D9_SDA, 8 → ARTEMIS_D8_SCL | Signal names on the same device | [B13](../../../functional_block_sensor_environmental/example/example_0002/README.md) |
| U7 | ARTEMIS_MODULESMD | D8 → ARTEMIS_D8_SCL, D9 → ARTEMIS_D9_SDA, D40 → ARTEMIS_D40_SDA4, ~D39 → ARTEMIS_D39_SCL4 | Signal names on the same device | [B11](../../../functional_block_controller_module_artemis/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Artemis Global Tracker](summary.svg)](summary.svg)
<!-- atlas-category:end -->

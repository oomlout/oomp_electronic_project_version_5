<!-- atlas-category:start -->
# I²C · Spark Fun Lo Ra Serial 868 MHz 1 W

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0524 · 81c270

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_868_mhz_1_w_current/README.md) · [Board pattern](../../../board_pattern_radio_serial/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lo_ra_serial_spark_fun_lo_ra_serial_868_mhz_1_w_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 27.44 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | QWIIC_RIGHT_ANGLE | 3 → D20/SDA, 4 → D21/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0114/README.md) |
| JP9 | JUMPER-SMT_3_2-NC_TRACE_SILK | 1 → SCL_PU1, 3 → SDA_PU1 | Signal names on the same device | [B5](../../../functional_block_communication_i2c_pullups/example/example_0231/README.md) |
| U2 | ATSAMD21G-A | 31 → D20/SDA, 32 → D21/SCL | Signal names on the same device | [B13](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Lo Ra Serial 868 MHz 1 W](summary.svg)](summary.svg)
<!-- atlas-category:end -->

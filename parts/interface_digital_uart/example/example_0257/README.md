<!-- atlas-category:start -->
# UART · SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0257 · 7b8ce7

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_zed_x20_p_spark_fun_gnss_zed_x20_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 43.18 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | DF5A5.6LFU | 1 → TX1/POCI, 3 → RX1/PICO | Signal names on the same device | [B14](../../../functional_block_analog_diode/example/example_0473/README.md) |
| D8 | DF5A5.6LFU | 1 → RX2, 3 → TX2 | Signal names on the same device | [B17](../../../functional_block_analog_diode/example/example_0476/README.md) |
| J3 | Conn_01x09 | 2 → TX1/POCI, 3 → RX1/PICO, 5 → RX2, 6 → TX2 | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0108/README.md) |
| U5 | ZED-X20P | 26 → RX2, 27 → TX2, 42 → TX1/POCI, 43 → RX1/PICO, 46 → TX_READY | Signal names on the same device | [B23](../../../functional_block_communication_gnss/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on SparkFun Allband GNSS RTK Breakout - ZED-X20P (Qwiic)](summary.svg)](summary.svg)
<!-- atlas-category:end -->

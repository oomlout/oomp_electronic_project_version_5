<!-- atlas-category:start -->
# UART · GNSS Flex Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0143 · 440156

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gnss_flex_breakout_gnss_flex_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 63.5 × 50.8 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| D10 | DF5A5.6LFU | 1 → TX3, 5 → RX3 | Signal names on the same device | [B57](../../../functional_block_protection_esd/example/example_0004/README.md) |
| D11 | DF5A5.6LFU | 1 → RX4, 3 → TX4, 4 → TX4, 5 → RX4 | Signal names on the same device | [B58](../../../functional_block_protection_esd/example/example_0005/README.md) |
| D12 | DF5A5.6LFU | 1 → TX2, 5 → RX2 | Signal names on the same device | [B59](../../../functional_block_protection_esd/example/example_0006/README.md) |
| D13 | DF5A5.6LFU | 1 → TX1, 5 → RX1 | Signal names on the same device | [B60](../../../functional_block_protection_esd/example/example_0007/README.md) |
| D14 | DF5A5.6LFU | 1 → RX2, 5 → TX2 | Signal names on the same device | [B61](../../../functional_block_protection_esd/example/example_0008/README.md) |
| D16 | DF5A5.6LFU | 1 → TX1, 5 → RX1 | Signal names on the same device | [B63](../../../functional_block_protection_esd/example/example_0010/README.md) |
| J12 | Conn_02x10 | 6 → TX3, 8 → RX3, 10 → TX2, 11 → TX4, 12 → RX2, 13 → RX4, 15 → TX1, 19 → RX1 | Signal names on the same connector | [B37](../../../functional_block_connector_header/example/example_1747/README.md) |
| J13 | JST_Locking_6 | 2 → RX1, 3 → TX1 | Signal names on the same connector | [B39](../../../functional_block_connector_jst/example/example_0090/README.md) |
| J4 | Conn_01x19 | 4 → RX1, 5 → TX1, 8 → RX2, 9 → TX2, 12 → RX3, 13 → TX3, 16 → RX4, 17 → TX4 | Signal names on the same connector | [B36](../../../functional_block_connector_header/example/example_1746/README.md) |
| J5 | JST_Locking_6 | 2 → TX2, 3 → RX2 | Signal names on the same connector | [B40](../../../functional_block_connector_jst/example/example_0091/README.md) |
| U3 | 74HC4066BQ | 2 → RX1, 3 → TX1 | Signal names on the same device | [B25](../../../functional_block_analog_switch/example/example_0010/README.md) |
| U5 | 74HC4066BQ | 2 → RX2, 3 → TX2 | Signal names on the same device | [B26](../../../functional_block_analog_switch/example/example_0011/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on GNSS Flex Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->

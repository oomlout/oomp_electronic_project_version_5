<!-- atlas-category:start -->
# SPI · A111 Pulsed Radar Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0061 · 259aa0

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_pulsed_radar_breakout_a111_a111_pulsed_radar_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_spi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_pulsed_radar_breakout_a111_a111_pulsed_radar_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 33.02 × 39.37 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | CONN_09NO_SILK | 2 → SCLK_RPI, 3 → MISO_RPI, 4 → MOSI_RPI | Signal names on the same connector | [B6](../../../functional_block_connector_header_breakout/example/example_0001/README.md) |
| J4 | RASPBERRYPI-26-PIN-GPIO | 19 → MOSI_RPI, 21 → MISO_RPI, 23 → SCLK_RPI | Signal names on the same connector | [B7](../../../functional_block_connector_header_raspberry_pi/example/example_0016/README.md) |
| U1 | A111 | K2 → SCLK, K3 → MISO, K6 → MOSI | Signal names on the same device | [B3](../../../functional_block_sensor_radar_a111/example/example_0001/README.md) |
| U4 | TXB0108DQSR | 2 → SCLK, 3 → MISO, 8 → MOSI, 13 → MOSI_RPI, 18 → MISO_RPI, 19 → SCLK_RPI | Signal names on the same device | [B8](../../../functional_block_level_translation_integrated_txb0108/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on A111 Pulsed Radar Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->

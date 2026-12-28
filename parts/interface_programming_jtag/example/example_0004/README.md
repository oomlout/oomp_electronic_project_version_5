<!-- atlas-category:start -->
# JTAG · Spark Fun Io T Red Board ESP32

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Programming and debug](../../../interface_programming/README.md) / [JTAG](../../README.md)

interface_programming_jtag · example_0004 · 3ccaa4

Test clock and mode select control the serial test chain. Check the data paths as well.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_esp32_spark_fun_io_t_red_board_esp32_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J4 | CONN_05X20.05_IN_PTH_SILK | 2 → ESP32_GPIO14_TMS, 4 → ESP32_GPIO13_TCK, 6 → ESP32_GPIO15_TDO, 8 → ESP32_GPIO12_TDI | Signal names on the same connector | [B65](../../../functional_block_connector_header/example/example_1686/README.md) |
| U1 | ESP-WROOM-3232D | 13 → ESP32_GPIO14_TMS, 14 → ESP32_GPIO12_TDI, 16 → ESP32_GPIO13_TCK, 23 → ESP32_GPIO15_TDO | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_esp32/example/example_0044/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![JTAG on Spark Fun Io T Red Board ESP32](summary.svg)](summary.svg)
<!-- atlas-category:end -->

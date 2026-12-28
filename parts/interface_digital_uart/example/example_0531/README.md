<!-- atlas-category:start -->
# UART · Spark Fun Thing Plus ESP32 WROOM C

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0531 · feec75

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_esp32/example/example_0013/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_esp32_wroom_c_spark_fun_thing_plus_esp32_wroom_c_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 59.69 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | THING_PLUS_LOGICAL | 14 → ESP_17/TP_TX, 15 → ESP_16/TP_RX | Signal names on the same connector | [B23](../../../functional_block_connector_header_thing_plus/example/example_0015/README.md) |
| U2 | ESP-WROOM-3232D-NARROW | 27 → ESP_16/TP_RX, 28 → ESP_17/TP_TX | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_esp32/example/example_0057/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on Spark Fun Thing Plus ESP32 WROOM C](summary.svg)](summary.svg)
<!-- atlas-category:end -->

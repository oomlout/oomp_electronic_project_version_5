<!-- atlas-category:start -->
# I²C · ESP32 Thing Plus UFL

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0068 · 0fbcce

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | CONN_12SM_SQ_NO_SILK | 11 → SCL, 12 → SDA | Signal names on the same connector | [B19](../../../functional_block_connector_header/example/example_2652/README.md) |
| J3 | QWIIC_CONNECTORJS-1MM | 3 → SDA, 4 → SCL | Signal names on the same connector | [B22](../../../functional_block_connector_qwiic/example/example_0001/README.md) |
| U5 | ESP-WROOM-32EU | 36 → SCL, 37 → SDA | Signal names on the same device | [B4](../../../functional_block_controller_module_esp32/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on ESP32 Thing Plus UFL](summary.svg)](summary.svg)
<!-- atlas-category:end -->

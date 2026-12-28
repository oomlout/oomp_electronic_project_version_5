<!-- atlas-category:start -->
# I²C · SparkFun IoT RedBoard - RP2350

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0594 · 933e6f

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2350/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_io_t_red_board_rp2350_spark_fun_io_t_red_board_rp2350_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| H1 | RedBoard | D18 → /IO4_SDA, D19 → /IO5_SCL | Signal names on the same connector | [B61](../../../functional_block_connector_header_redboard/example/example_0002/README.md) |
| J11 | Conn_01x22_FPC_0.5mm_HSTX_Vertical | 2 → /IO4_SDA, 3 → /IO5_SCL | Signal names on the same connector | [B56](../../../functional_block_connector_flex/example/example_0027/README.md) |
| J13 | Qwiic_RA | 3 → /IO4_SDA, 4 → /IO5_SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0125/README.md) |
| J8 | Conn_01x10_SMD_Combined | 1 → /IO5_SCL, 2 → /IO4_SDA | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0125/README.md) |
| U1 | RP2350B | 1 → /IO4_SDA, 2 → /IO5_SCL | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_rp2350/example/example_0004/README.md) |
| U8 | MAX17048 | 7 → /IO5_SCL, 8 → /IO4_SDA | Signal names on the same device | [B48](../../../functional_block_battery_fuel_gauge/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun IoT RedBoard - RP2350](summary.svg)](summary.svg)
<!-- atlas-category:end -->

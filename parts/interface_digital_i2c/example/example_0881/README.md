<!-- atlas-category:start -->
# I²C · SparkFun HSTX to DVI Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0881 · dcd7eb

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_hstx_to_dvi_breakout_spark_fun_hstx_to_dvi_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_dvi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_hstx_to_dvi_breakout_spark_fun_hstx_to_dvi_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Conn_01x22_FPC_0.5mm_RA | 2 → /SDA, 3 → /SCL | Signal names on the same connector | [B8](../../../functional_block_connector_flex/example/example_0032/README.md) |
| J2 | HDMI | 15 → /5V_SCL, 16 → /5V_SDA | Signal names on the same connector | [B9](../../../functional_block_connector_hdmi/example/example_0007/README.md) |
| Q1 | BSS138 | 1 → /SDA, 3 → /5V_SCL, 4 → /SCL, 6 → /5V_SDA | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0058/README.md) |
| R1 | 10k | 1 → /SDA, 3 → /5V_SCL, 5 → /SCL, 7 → /5V_SDA | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0058/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on SparkFun HSTX to DVI Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->

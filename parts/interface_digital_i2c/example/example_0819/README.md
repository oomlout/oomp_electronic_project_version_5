<!-- atlas-category:start -->
# I²C · Spark Fun Free So C2

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0819 · c8cbe4

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 116.84 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | 2A/20V | D1 → DEBUG_P12.1_SDA, D2 → DEBUG_P12.0_SCL, G1 → !DEBUG_P2.7_SDA_PU_EN, G2 → !DEBUG_P2.6_SCL_PU_EN | Signal names on the same device | [B48](../../../functional_block_analog_transistor/example/example_0308/README.md) |
| U7 | CY8C5868LTI-LP039 | 1 → !DEBUG_P2.6_SCL_PU_EN, 2 → !DEBUG_P2.7_SDA_PU_EN, 38 → DEBUG_P12.1_SDA, 39 → DEBUG_P12.0_SCL | Signal names on the same device | [B89](../../../functional_block_programming_debug_controller/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun Free So C2](summary.svg)](summary.svg)
<!-- atlas-category:end -->

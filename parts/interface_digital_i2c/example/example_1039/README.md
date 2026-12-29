<!-- atlas-category:start -->
# I²C · PiOled

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1039 · 8981b5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/README.md) · [Board pattern](../../../board_pattern_adapter_display/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_computergeek1507_ki_cad_designs_pi_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 13.9824 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | Raspberry_Pi_2_3 | 3 → I2C_SDA, 5 → I2C_SCL | Signal names on the same connector | [B1](../../../functional_block_connector_header_gpio/example/example_0027/README.md) |
| J3 | OLED | 1 → I2C_SDA, 2 → I2C_SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_header/example/example_0010/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on PiOled](summary.svg)](summary.svg)
<!-- atlas-category:end -->

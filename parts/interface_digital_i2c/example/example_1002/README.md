<!-- atlas-category:start -->
# I²C · Micro Mod Ethernet Function Board W5500

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1002 · fa03be

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/README.md) · [Board pattern](../../../board_pattern_interface_ethernet/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_function_ethernet_w5500_micro_mod_ethernet_function_board_w5500_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38 × 65 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J11 | MICROMOD_STANDARD | 19 → I2C_SDA, 21 → I2C_SCL | Signal names on the same connector | [B50](../../../functional_block_connector_card_edge/example/example_0008/README.md) |
| U1 | EEPROM | 5 → I2C_SDA, 6 → I2C_SCL | Signal names on the same device | [B52](../../../functional_block_memory_eeprom/example/example_0023/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Micro Mod Ethernet Function Board W5500](summary.svg)](summary.svg)
<!-- atlas-category:end -->

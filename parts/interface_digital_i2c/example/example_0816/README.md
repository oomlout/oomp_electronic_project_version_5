<!-- atlas-category:start -->
# I²C · Thing Plus MGM240 P

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0816 · c84430

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_mgm240p/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_mgm240_p_thing_plus_mgm240_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 22.86 × 58.42 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | THING_PLUS_LOGICAL | 1 → SDA/PB04, 2 → SCL/PB03 | Signal names on the same connector | [B49](../../../functional_block_connector_header_thing_plus/example/example_0011/README.md) |
| J3 | QWIIC_RIGHT_ANGLE | 3 → SDA/PB04, 4 → SCL/PB03 | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0165/README.md) |
| U1 | MGM240P | 2 → SDA/PB04, 3 → SCL/PB03 | Signal names on the same device | [B9](../../../functional_block_controller_module_mgm240p/example/example_0001/README.md) |
| U3 | EFM32GG12B410F1024GL120 | G13 → DBG_SDA, H12 → DBG_SDA, H13 → DBG_SCL, J12 → DBG_SDA | Signal names on the same device | [B8](../../../functional_block_controller_microcontroller_efm32/example/example_0001/README.md) |
| U5 | MAX17048 | 7 → SCL/PB03, 8 → SDA/PB04 | Signal names on the same device | [B38](../../../functional_block_battery_fuel_gauge/example/example_0028/README.md) |
| U6 | M24C02-FMC6TG | 5 → DBG_SDA, 6 → DBG_SCL | Signal names on the same device | [B52](../../../functional_block_memory_eeprom/example/example_0013/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Thing Plus MGM240 P](summary.svg)](summary.svg)
<!-- atlas-category:end -->

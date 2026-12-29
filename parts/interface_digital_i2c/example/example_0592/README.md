<!-- atlas-category:start -->
# I²C · Micro Mod Environmental

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0592 · 92a57e

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_environmental_sensor_function_board_micro_mod_environmental_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_multi_parameter/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_environmental_sensor_function_board_micro_mod_environmental_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 38 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | MICROMOD_FUNCTION_STANDARD | 19 → SDA, 21 → SCL | Signal names on the same connector | [B16](../../../functional_block_connector_contact/example/example_0346/README.md) |
| U1 | SGP40 | 3 → SDA, 6 → SCL | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_sgp40/example/example_0002/README.md) |
| U2 | EEPROM | 5 → SDA, 6 → SCL | Signal names on the same device | [B17](../../../functional_block_memory_eeprom/example/example_0012/README.md) |
| U3 | SHTC3 | 2 → SCL, 3 → SDA | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_shtc3/example/example_0004/README.md) |
| U5 | STC31 | 4 → SCL, 7 → SDA | Signal names on the same device | [B6](../../../functional_block_sensor_environmental_stc31/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Micro Mod Environmental](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · Adafruit MPR pressure sensor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0167 · 267362

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mprls_pressure_sensor_breakout_pcb_adafruit_mpr_pressure_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_fluid_pressure/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mprls_pressure_sensor_breakout_pcb_adafruit_mpr_pressure_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 16.5116 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X770MIL | 4 → SCL, 5 → SDA | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0194/README.md) |
| Q2 | 2N7002D | 1 → SCL_3V, 3 → SDA, 4 → SDA_3V, 6 → SCL | Signal names on the same device | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) |
| R3 | 10K | 5 → SDA_3V, 6 → SDA, 7 → SCL_3V, 8 → SCL | Signal names on the same device | [B1](../../../functional_block_configuration_resistor_network/example/example_0051/README.md) |
| U$18 | MPR_SERIES_I2C_PRESSURE | 2 → SDA_3V, 3 → SCL_3V | Signal names on the same device | [B4](../../../functional_block_sensor_environmental_mprseriesi2cpressure/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MPR pressure sensor](summary.svg)](summary.svg)
<!-- atlas-category:end -->

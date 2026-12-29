<!-- atlas-category:start -->
# I²C · Adafruit LC709203 F Li Poly Li Ion Fuel Gauge and Battery Monitor

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0265 · 3f4570

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current/README.md) · [Board pattern](../../../board_pattern_power_battery_fuel_gauge/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_lc709203_f_pcb_adafruit_lc709203_f_li_poly_li_ion_fuel_gauge_and_battery_monitor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0054/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0054/README.md) |
| IC1 | LC709203F | 7 → SDA, 8 → SCL | Signal names on the same device | [B5](../../../functional_block_battery_fuel_gauge_lc709203f/example/example_0001/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0054/README.md) |
| R3 | 10K | 7 → SDA, 8 → SCL | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0075/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit LC709203 F Li Poly Li Ion Fuel Gauge and Battery Monitor](summary.svg)](summary.svg)
<!-- atlas-category:end -->

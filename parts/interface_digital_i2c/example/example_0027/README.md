<!-- atlas-category:start -->
# I²C · Adafruit MAX17048 STEMMA

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0027 · 06100a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_max17048_pcb_adafruit_max17048_stemma_current/README.md) · [Board pattern](../../../board_pattern_power_battery_fuel_gauge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_max17048_pcb_adafruit_max17048_stemma_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 25.4 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN3 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0008/README.md) |
| CONN4 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0008/README.md) |
| JP1 | HEADER-1X670MIL | 3 → SCL, 4 → SDA | Signal names on the same connector | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0008/README.md) |
| R3 | 10K | 7 → SDA, 8 → SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0007/README.md) |
| X3 | MAX17048/T | 7 → SCL, 8 → SDA | Signal names on the same connector | [B4](../../../functional_block_battery_fuel_gauge_max17048/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MAX17048 STEMMA](summary.svg)](summary.svg)
<!-- atlas-category:end -->

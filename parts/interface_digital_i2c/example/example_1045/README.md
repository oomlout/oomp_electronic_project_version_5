<!-- atlas-category:start -->
# I²C · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1045 · b15559

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 73.025 × 74 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATSAMD21G18A-MU | 13 → D6_SDA, 14 → D7_SCL, 21 → D8_SDA, 22 → D9_SCL | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller/example/example_0009/README.md) |
| IC3A0 | SCD30 | 3 → D7_SCL, 4 → D6_SDA | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_carbon_dioxide/example/example_0001/README.md) |
| IC3B0 | SCD4X | 9 → D7_SCL, 10 → D6_SDA | Signal names on the same device | [B5](../../../functional_block_sensor_environmental_carbon_dioxide/example/example_0001/README.md) |
| IC4 | ATECC608A-MAHDA | 5 → D8_SDA, 6 → D9_SCL | Signal names on the same device | [B8](../../../functional_block_security_authentication/example/example_0010/README.md) |
| IC7A0 | BMP280 | 3 → D8_SDA, 4 → D9_SCL | Signal names on the same device | [B7](../../../functional_block_sensor_environmental_pressure/example/example_0001/README.md) |
| IC7B0 | LPS22HB | 2 → D9_SCL, 4 → D8_SDA | Signal names on the same device | [B7](../../../functional_block_sensor_environmental_pressure/example/example_0001/README.md) |
| J4 | Qwiic | 3 → D6_SDA, 4 → D7_SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0206/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on CO2-Ampel-Pro_v12](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C bus pull-up resistor · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0484 · b15559

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 10k | 1 → D8_SDA, 2 → +3V3 | Direct pull-up to +3V3 | [B7](../../../functional_block_sensor_environmental_pressure/example/example_0001/README.md) |
| R14 | 10k | 1 → D9_SCL, 2 → +3V3 | Direct pull-up to +3V3 | [B7](../../../functional_block_sensor_environmental_pressure/example/example_0001/README.md) |
| R8 | 10k | 1 → D6_SDA, 2 → +3V3 | Direct pull-up to +3V3 | [B5](../../../functional_block_sensor_environmental_carbon_dioxide/example/example_0001/README.md) |
| R9 | 10k | 1 → D7_SCL, 2 → +3V3 | Direct pull-up to +3V3 | [B5](../../../functional_block_sensor_environmental_carbon_dioxide/example/example_0001/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

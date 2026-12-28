<!-- atlas-category:start -->
# I²C · HX711 Load Cell easyC

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0048 · 0b3ba5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/README.md) · [Board pattern](../../../board_pattern_sensor_interface_load_cell/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_with_easy_c_hardware_design_sensor_load_cell_hx711_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38 × 22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| K3 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| K5 | easyC-SMD | 1 → SCL, 2 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| U2 | ATTINY404-SSNR | 8 → SDA, 9 → SCL | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_avr_attiny404/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on HX711 Load Cell easyC](summary.svg)](summary.svg)
<!-- atlas-category:end -->

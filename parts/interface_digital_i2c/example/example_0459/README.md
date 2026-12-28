<!-- atlas-category:start -->
# I²C · Adafruit Neo Trellis M4

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0459 · 726526

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/README.md) · [Board pattern](../../../board_pattern_controller_keypad/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_neo_trellis_m4_pcb_and_enclosure_adafruit_neo_trellis_m4_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 120.015 × 60 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_RASMT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B64](../../../functional_block_connector_i2c/example/example_0005/README.md) |
| IC4 | ATSAMD51G_TQFN48 | 7 → SDA, 8 → SCL, 21 → SDA1, 22 → SCL1 | Signal names on the same device | [B37](../../../functional_block_controller_microcontroller_atsamd51gtqfn48/example/example_0002/README.md) |
| JP1 | HEADER-1X5EDGESMT | 4 → SCL, 5 → SDA | Signal names on the same connector | [B59](../../../functional_block_connector_header/example/example_0557/README.md) |
| JP2 | HEADER-1X5EDGESMT | 4 → SCL, 5 → SDA | Signal names on the same connector | [B60](../../../functional_block_connector_header/example/example_0558/README.md) |
| JP3 | HEADER-1X5EDGESMT | 4 → SCL, 5 → SDA | Signal names on the same connector | [B61](../../../functional_block_connector_header/example/example_0559/README.md) |
| JP4 | HEADER-1X5EDGESMT | 4 → SCL, 5 → SDA | Signal names on the same connector | [B62](../../../functional_block_connector_header/example/example_0560/README.md) |
| R2 | 10K | 3 → SDA, 4 → SCL | Signal names on the same device | [B35](../../../functional_block_configuration_resistor_network/example/example_0133/README.md) |
| U4 | ACCEL_ADXL343 | 13 → SDA1, 14 → SCL1 | Signal names on the same device | [B39](../../../functional_block_sensor_motion_adxl343/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Neo Trellis M4](summary.svg)](summary.svg)
<!-- atlas-category:end -->

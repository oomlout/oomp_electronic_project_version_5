<!-- atlas-category:start -->
# I²C · Adafruit EYESPI Pi Beret

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0325 · 4e059b

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_eyespi_pi_beret_pcb_adafruit_eyespi_pi_beret_current/README.md) · [Board pattern](../../../board_pattern_passive_adapter_display/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_eyespi_pi_beret_pcb_adafruit_eyespi_pi_beret_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 15 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN2 | STEMMA_I2C_QT | 3 → SDA, 4 → SCL | Signal names on the same connector | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0179/README.md) |
| R4 | 10K Pack | 7 → SCL, 8 → SDA | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0098/README.md) |
| RPI2 | RASPBERRYPI_BPLUS_2X20_THMSMT | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B7](../../../functional_block_connector_header_raspberry_pi/example/example_0006/README.md) |
| X1 | EYE_SPI_DISPLAY_FLIP | 13 → SCL, 14 → SDA | Signal names on the same connector | [B6](../../../functional_block_connector_fpc_eyespi/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit EYESPI Pi Beret](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · AS726x Spectral

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0976 · f4dbc1

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.94 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| FTDI1 | HEADER-1X7ROUND | 4 → RX/SCL, 5 → TX/SDA | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_1222/README.md) |
| JP2 | HEADER-1X7ROUND | 4 → RX/SCL, 5 → TX/SDA | Signal names on the same connector | [B9](../../../functional_block_connector_header/example/example_1223/README.md) |
| Q3 | BSS138 | 1 → TX/SDA_3V, 3 → RX/SCL, 4 → RX/SCL_3V, 6 → TX/SDA | Signal names on the same device | [B1](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0049/README.md) |
| R8 | 10k | 1 → RX/SCL, 2 → TX/SDA_3V, 3 → RX/SCL_3V, 4 → TX/SDA | Signal names on the same device | [B1](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0049/README.md) |
| U2 | AS7262-BLGT | 11 → RX/SCL_3V, 12 → TX/SDA_3V | Signal names on the same device | [B5](../../../functional_block_sensor_optical_as726x/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on AS726x Spectral](summary.svg)](summary.svg)
<!-- atlas-category:end -->

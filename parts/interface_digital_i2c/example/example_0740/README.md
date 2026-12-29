<!-- atlas-category:start -->
# I²C · Adafruit FT232 H

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0740 · b60507

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | STEMMA_I2C_QT | 3 → D1/SDA/MOSI, 4 → D0/SCL/SCK | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0147/README.md) |
| IC2 | FT232HQ | 13 → D0/SCL/SCK, 14 → D1/SDA/MOSI, 15 → D2/SDA/MISO | Signal names on the same device | [B15](../../../functional_block_communication_usb_bridge_ft232h/example/example_0002/README.md) |
| JP1 | HEADER-1X11 | 4 → D0/SCL/SCK, 5 → D1/SDA/MOSI, 6 → D2/SDA/MISO | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0147/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit FT232 H](summary.svg)](summary.svg)
<!-- atlas-category:end -->

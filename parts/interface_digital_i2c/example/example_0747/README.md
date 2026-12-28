<!-- atlas-category:start -->
# I²C · Adafruit RGB Matrix HAT

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0747 · b7d1fe

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_rgb_matrix_hat_pcb_adafruit_rgb_matrix_hat_current/README.md) · [Board pattern](../../../board_pattern_display_shield_matrix/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_rgb_matrix_hat_pcb_adafruit_rgb_matrix_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 56.5 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 1 → SDA, 2 → SCL | Signal names on the same connector | [B8](../../../functional_block_connector_header/example/example_1200/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_HATSLOTS | 3 → SDA, 5 → SCL | Signal names on the same connector | [B24](../../../functional_block_connector_host_raspberry_pi/example/example_0016/README.md) |
| U4 | DS1307 | 5 → SDA, 6 → SCL | Signal names on the same device | [B3](../../../functional_block_clock_realtime_ds1307/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit RGB Matrix HAT](summary.svg)](summary.svg)
<!-- atlas-category:end -->

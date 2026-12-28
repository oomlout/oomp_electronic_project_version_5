<!-- atlas-category:start -->
# I²C · Adafruit Lo Ra Radio Bonnet with OLED

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0961 · f00edd

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_radio_bonnet_pcb_adafruit_lo_ra_radio_bonnet_with_oled_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.6604 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 1 → SDA, 2 → SCL | Signal names on the same connector | [B15](../../../functional_block_connector_header/example/example_1200/README.md) |
| LCD1 | OLED 128x32 | 10 → SCL, 11 → SDA | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0017/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B19](../../../functional_block_connector_host_raspberry_pi/example/example_0021/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Lo Ra Radio Bonnet with OLED](summary.svg)](summary.svg)
<!-- atlas-category:end -->

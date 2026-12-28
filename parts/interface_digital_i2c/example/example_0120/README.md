<!-- atlas-category:start -->
# I²C · Adafruit Eyes Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0120 · 19b828

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_spi/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_animated_eyes_bonnet_pcb_adafruit_eyes_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 1 → SCL, 2 → SDA | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0138/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_PHAT | 3 → SDA, 5 → SCL | Signal names on the same connector | [B13](../../../functional_block_connector_header_raspberry_pi/example/example_0002/README.md) |
| U1 | ADS1015IDGST | 9 → SDA, 10 → SCL | Signal names on the same device | [B1](../../../functional_block_analog_converter_ads1015/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Eyes Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->

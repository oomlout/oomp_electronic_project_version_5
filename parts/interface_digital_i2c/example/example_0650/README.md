<!-- atlas-category:start -->
# I²C · Adafruit Joy Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0650 · a304ef

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_joy_bonnet_pcb_adafruit_joy_bonnet_current/README.md) · [Board pattern](../../../board_pattern_input_joystick/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_joy_bonnet_pcb_adafruit_joy_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.6604 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RPI1 | RASPBERRYPI_BPLUS_BONNETSMT | 3 → SDA, 5 → SCL | Signal names on the same connector | [B2](../../../functional_block_connector_header_raspberry_pi/example/example_0013/README.md) |
| U1 | ADS1015 | 9 → SDA, 10 → SCL | Signal names on the same device | [B1](../../../functional_block_input_joystick/example/example_0005/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Joy Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->

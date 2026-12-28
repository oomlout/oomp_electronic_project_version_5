<!-- atlas-category:start -->
# I²C · Adafruit 128x64 OLED Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1001 · f9ed87

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_128x64_oled_bonnet_for_raspberry_pi_pcb_adafruit_128x64_oled_bonnet_current/README.md) · [Board pattern](../../../board_pattern_display_shield_i2c/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_128x64_oled_bonnet_for_raspberry_pi_pcb_adafruit_128x64_oled_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.6604 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 3 → SDA, 5 → SCL, S3 → SDA, S5 → SCL | Signal names on the same connector | [B3](../../../functional_block_connector_host_raspberry_pi/example/example_0022/README.md) |
| U1 | UG-2864HSWEG01 | 18 → SCL, 19 → SDA, 20 → SDA | Signal names on the same device | [B1](../../../functional_block_display_panel_oled/example/example_0019/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit 128x64 OLED Bonnet](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · Adafruit Charlie Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0179 · 297563

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_7x15_charlie_plex_led_feather_wing_adafruit_charlie_wing_current/README.md) · [Board pattern](../../../board_pattern_lighting_matrix/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_7x15_charlie_plex_led_feather_wing_adafruit_charlie_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| MS1 | FEATHERWING | 17 → SDA, 18 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_header_feather/example/example_0005/README.md) |
| R5 | 10K | 1 → SCL, 2 → SDA | Signal names on the same device | [B1](../../../functional_block_configuration_resistor_network/example/example_0057/README.md) |
| U1 | IS31FL3731-SALS2 | 19 → SDA, 20 → SCL | Signal names on the same device | [B2](../../../functional_block_drive_led_is31fl3731/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Charlie Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->

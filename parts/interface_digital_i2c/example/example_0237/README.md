<!-- atlas-category:start -->
# I²C · Adafruit BMP388

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0237 · 382387

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 21.59 × 16.51 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X870MIL | 4 → SCK/SCL, 6 → SDI/SDA | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0314/README.md) |
| Q1 | 2N7002D | 3 → SDI/SDA, 6 → SCK/SCL | Signal names on the same device | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0013/README.md) |
| R3 | 10K | 6 → SDI/SDA, 8 → SCK/SCL | Signal names on the same device | [B3](../../../functional_block_configuration_resistor_network/example/example_0070/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit BMP388](summary.svg)](summary.svg)
<!-- atlas-category:end -->

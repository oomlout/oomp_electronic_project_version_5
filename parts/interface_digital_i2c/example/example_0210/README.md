<!-- atlas-category:start -->
# I²C · Adafruit LPS35 HW

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0210 · 32819d

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_lps3_x_pcb_adafruit_lps35_hw_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_atmospheric_pressure/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_lps3_x_pcb_adafruit_lps35_hw_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 20.32 × 16.51 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | IO HEADER | 4 → SCK/SCL, 6 → SDI/SDA | Signal names on the same connector | [B7](../../../functional_block_connector_header/example/example_0293/README.md) |
| Q1 | BSS138 DUAL | 3 → SDI/SDA, 6 → SCK/SCL | Signal names on the same device | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0012/README.md) |
| R3 | 10K | 6 → SDI/SDA, 8 → SCK/SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0070/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit LPS35 HW](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C · Adafruit DVI Breakout Board

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0445 · 6f4016

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_dvi_breakout_board_pcb_adafruit_dvi_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_interface_dvi/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_dvi_breakout_board_pcb_adafruit_dvi_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 30.48 × 19.05 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X3ROUND | 2 → SDA, 3 → SCL | Signal names on the same connector | [B4](../../../functional_block_connector_header/example/example_0548/README.md) |
| R1 | 10K | 3 → SDA, 4 → SCL | Signal names on the same device | [B2](../../../functional_block_configuration_resistor_network/example/example_0127/README.md) |
| U2 | 24LC02BT-I/OT | 1 → SCL, 3 → SDA | Signal names on the same device | [B5](../../../functional_block_memory_eeprom_24lc02/example/example_0002/README.md) |
| X1 | 47151-0001 | 15 → SCL, 16 → SDA | Signal names on the same connector | [B1](../../../functional_block_communication_dvi_series_network/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit DVI Breakout Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->

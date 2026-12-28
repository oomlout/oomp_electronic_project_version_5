<!-- atlas-category:start -->
# I²C · Adafruit Si471x PCB

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0892 · e15d81

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_si4713_pcb_adafruit_si471x_pcb_current/README.md) · [Board pattern](../../../board_pattern_radio_fm_transmitter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_si4713_pcb_adafruit_si471x_pcb_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 38.1 × 19.05 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X11 | 8 → SDA_5.0V, 9 → SCL_5.0V | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_1122/README.md) |
| U1 | Si471x | 7 → SCL_3.3V, 8 → SDA_3.3V | Signal names on the same device | [B12](../../../functional_block_communication_radio_si471x/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit Si471x PCB](summary.svg)](summary.svg)
<!-- atlas-category:end -->

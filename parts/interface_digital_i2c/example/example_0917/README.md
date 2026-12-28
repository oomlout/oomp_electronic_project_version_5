<!-- atlas-category:start -->
# I²C · Open Segment

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0917 · e4f940

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_open_segment_open_segment_current/README.md) · [Board pattern](../../../board_pattern_display_controller_seven_segment/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_open_segment_open_segment_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 38.1 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP13 | M02PTH | 1 → SDA, 2 → SCL | Signal names on the same connector | [B14](../../../functional_block_connector_header/example/example_2828/README.md) |
| JP2 | Connections | 5 → SDA, 6 → SCL | Signal names on the same connector | [B11](../../../functional_block_connector_header/example/example_2825/README.md) |
| U2 | ATMEGA328 | 27 → SDA, 28 → SCL | Signal names on the same device | [B4](../../../functional_block_controller_microcontroller_atmega328/example/example_0041/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Open Segment](summary.svg)](summary.svg)
<!-- atlas-category:end -->

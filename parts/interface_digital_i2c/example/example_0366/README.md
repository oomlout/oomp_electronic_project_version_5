<!-- atlas-category:start -->
# I²C · TSL2561 5V Rev A

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0366 · 581591

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_5v_rev_a_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ambient_light/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_5v_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 19.05 × 16.51 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X7THICKER | 6 → SDA_5V, 7 → SCL_5V | Signal names on the same connector | [B6](../../../functional_block_connector_header/example/example_0447/README.md) |
| U1 | LIGHT_TSL2561 | CLK → SCL, DATA → SDA | Signal names on the same device | [B4](../../../functional_block_sensor_optical_tsl2561/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on TSL2561 5V Rev A](summary.svg)](summary.svg)
<!-- atlas-category:end -->

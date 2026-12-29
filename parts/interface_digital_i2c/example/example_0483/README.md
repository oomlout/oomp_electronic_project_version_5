<!-- atlas-category:start -->
# I²C · TSL2561 v0.1

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0483 · 76e92a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_v0_1_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ambient_light/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_v0_1_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 17.78 × 17.018 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X676MIL | 4 → SCL, 5 → SDA | Signal names on the same connector | [B3](../../../functional_block_connector_header/example/example_0582/README.md) |
| U1 | TSL2561 | CLK → SCL, DATA → SDA | Signal names on the same device | [B2](../../../functional_block_sensor_optical_tsl2561/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on TSL2561 v0.1](summary.svg)](summary.svg)
<!-- atlas-category:end -->

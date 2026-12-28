<!-- atlas-category:start -->
# I²C · Adafruit FONA SIM5320 3 G Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0419 · 6963e5

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_cellular/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fona_simcom_3_g_breakout_pcb_adafruit_fona_sim5320_3_g_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 45.72 × 49.53 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP2 | HEADER-1X2ROUND | 1 → I2C_SDA, 2 → I2C_SCL | Signal names on the same connector | [B30](../../../functional_block_connector_header/example/example_0531/README.md) |
| U1 | SIM5320 | 55 → I2C_SCL, 56 → I2C_SDA | Signal names on the same device | [B1](../../../functional_block_communication_cellular_sim5320/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit FONA SIM5320 3 G Breakout](summary.svg)](summary.svg)
<!-- atlas-category:end -->

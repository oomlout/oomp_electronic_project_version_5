<!-- atlas-category:start -->
# I²C · Adafruit MONSTER M4 SK

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0794 · c32ede

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/README.md) · [Board pattern](../../../board_pattern_display_controller/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_monster_m4_sk_pcb_adafruit_monster_m4_sk_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 118.115 × 48.26 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| I2C0 | JST PH 4 | 3 → SDA, 4 → SCL | Signal names on the same connector | [B53](../../../functional_block_connector_i2c/example/example_0010/README.md) |
| IC2 | ATSAMD09D14A-MU | 15 → SDA_3V, 16 → SCL_3V | Signal names on the same device | [B10](../../../functional_block_controller_microcontroller_atsamd09d14amu/example/example_0005/README.md) |
| IC3 | ATSAMD51G_TQFN48 | 1 → SDA_3V, 2 → SCL_3V | Signal names on the same device | [B11](../../../functional_block_controller_microcontroller_atsamd51gtqfn48/example/example_0003/README.md) |
| IC4 | LIS3DH | 4 → SCL_3V, 6 → SDA_3V | Signal names on the same device | [B15](../../../functional_block_sensor_motion_lis3dh/example/example_0010/README.md) |
| JP1 | HEADER-1X9_JSTSH | 7 → SDA_3V, 8 → SCL_3V | Signal names on the same connector | [B55](../../../functional_block_connector_jst/example/example_0063/README.md) |
| JP2 | HEADER-1X9_JSTSH | 2 → SCL_3V, 3 → SDA_3V | Signal names on the same connector | [B56](../../../functional_block_connector_jst/example/example_0064/README.md) |
| R14 | 10K | 5 → SCL_3V, 6 → SCL, 7 → SDA_3V, 8 → SDA | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0254/README.md) |
| R19 | 10K | 7 → SCL_3V, 8 → SDA_3V | Signal names on the same device | [B5](../../../functional_block_configuration_resistor_network/example/example_0255/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MONSTER M4 SK](summary.svg)](summary.svg)
<!-- atlas-category:end -->

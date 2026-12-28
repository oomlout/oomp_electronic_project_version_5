<!-- atlas-category:start -->
# SPI · SHTC3 Breakout Bottom Jig

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0445 · fc42ea

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current/README.md) · [Board pattern](../../../board_pattern_test_fixture/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_humidity_sensor_shtc3_shtc3_breakout_bottom_jig_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 125.73 × 109.22 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | FLYING_JALAPENO | 29 → JALAPENO_MISO, 30 → JALAPENO_SCK, 59 → JALAPENO_MOSI | Signal names on the same connector | [B10](../../../functional_block_connector_test_fixture/example/example_0002/README.md) |
| U3 | 74LVC4066 | 1 → JALAPENO_MISO, 2 → TARGET_MISO, 3 → TARGET_MOSI, 4 → JALAPENO_MOSI, 8 → JALAPENO_SCK, 9 → TARGET_SCK | Signal names on the same device | [B2](../../../functional_block_analog_switch_74lvc4066/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on SHTC3 Breakout Bottom Jig](summary.svg)](summary.svg)
<!-- atlas-category:end -->

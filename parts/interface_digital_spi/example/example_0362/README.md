<!-- atlas-category:start -->
# SPI · ADXL345 Eval Board v11

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0362 · ca26dd

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/README.md) · [Board pattern](../../../board_pattern_sensor_evaluation_accelerometer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_adxl345_eval_adxl345_eval_board_v11_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 69.85 × 68.58 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | ATMEGA168 | 15 → MOSI, 16 → MISO, 17 → SCK, 24 → ACCEL_SCK | Signal names on the same device | [B5](../../../functional_block_controller_microcontroller_atmega168/example/example_0008/README.md) |
| U3 | USD-SOCKETNEW | 3 → MOSI, 5 → SCK, 7 → MISO | Signal names on the same device | [B21](../../../functional_block_memory_removable/example/example_0097/README.md) |
| U4 | AVR_SPI_PRG_6PTH | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same device | [B25](../../../functional_block_programming_isp/example/example_0027/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on ADXL345 Eval Board v11](summary.svg)](summary.svg)
<!-- atlas-category:end -->

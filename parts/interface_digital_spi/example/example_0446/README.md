<!-- atlas-category:start -->
# SPI · ADXL362 Wake On Shake

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0446 · fd0a22

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0032/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wake_on_shake_adxl362_wake_on_shake_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 43.18 × 24.13 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | PROG_HDR | 1 → MISO, 3 → SCK, 4 → MOSI | Signal names on the same connector | [B13](../../../functional_block_programming_isp/example/example_0032/README.md) |
| U1 | ADXL362 | P$4 → SCK, P$6 → MISO, P$7 → MOSI | Signal names on the same device | [B4](../../../functional_block_sensor_motion_adxl362/example/example_0002/README.md) |
| U2 | ATTINY2313A | 17 → MOSI, 18 → MISO, 19 → SCK | Signal names on the same device | [B2](../../../functional_block_controller_microcontroller_attiny2313/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on ADXL362 Wake On Shake](summary.svg)](summary.svg)
<!-- atlas-category:end -->

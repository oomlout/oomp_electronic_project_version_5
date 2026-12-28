<!-- atlas-category:start -->
# SPI · Adafruit E Ink Bonnet for Raspberry Pi

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0015 · 0b993b

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_e_ink_bonnet_for_raspberry_pi_pcb_adafruit_e_ink_bonnet_for_raspberry_pi_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 65 × 30.734 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| CONN1 | HEADER-1X25 | 13 → MOSI, 14 → MISO, 15 → SCLK | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0013/README.md) |
| EINK1 | EINK_24PIN_CONNECTOR | 13 → SCLK, 14 → MISO | Signal names on the same device | [B1](../../../functional_block_display_eink/example/example_0002/README.md) |
| RPI1 | RASPBERRYPI_BPLUS_BONNET_THMSMT | 19 → MOSI, 21 → MISO, 23 → SCLK, S19 → MOSI, S21 → MISO, S23 → SCLK | Signal names on the same connector | [B13](../../../functional_block_connector_host_raspberry_pi/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit E Ink Bonnet for Raspberry Pi](summary.svg)](summary.svg)
<!-- atlas-category:end -->

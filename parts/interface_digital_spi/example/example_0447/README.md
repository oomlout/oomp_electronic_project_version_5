<!-- atlas-category:start -->
# SPI · sparkfun photon redboard

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0447 · fe0019

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_sparkfun_photon_red_board_sparkfun_photon_redboard_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_red_board_sparkfun_photon_redboard_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 68.58 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP5 | ARDUINO_R3_NOISPLOCKING | A3 → A3/SPI_SCK, A4 → A4/SPI_MISO, A5 → A5/SPI_MOSI, D11 → A5/SPI_MOSI, D12 → A4/SPI_MISO, D13 → A3/SPI_SCK | Signal names on the same connector | [B10](../../../functional_block_connector_contact/example/example_0453/README.md) |
| U1 | WM-N-BM-14 | 21 → A4/SPI_MISO, 22 → A3/SPI_SCK, 23 → A5/SPI_MOSI | Signal names on the same device | [B6](../../../functional_block_controller_module_wm_n_bm_14/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on sparkfun photon redboard](summary.svg)](summary.svg)
<!-- atlas-category:end -->

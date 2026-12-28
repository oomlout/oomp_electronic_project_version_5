<!-- atlas-category:start -->
# SPI · Adafruit T Cobbler Plus

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0337 · bec89a

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cobber_pcbs_adafruit_t_cobbler_plus_current/README.md) · [Board pattern](../../../board_pattern_passive_adapter_i2c/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cobber_pcbs_adafruit_t_cobbler_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 58.42 × 73.66 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP1 | HEADER-1X20ROUND | 10 → Net-(X1-SPI_MOSI/GPIO10), 11 → Net-(X1-SPI_MISO/GPIO9), 12 → Net-(X1-SPI_SCLK/GPIO11) | Signal names on the same connector | [B2](../../../functional_block_connector_header/example/example_0890/README.md) |
| X1 | RASPBERRYPI_B+_IDC | 19 → Net-(X1-SPI_MOSI/GPIO10), 21 → Net-(X1-SPI_MISO/GPIO9), 23 → Net-(X1-SPI_SCLK/GPIO11) | Signal names on the same connector | [B1](../../../functional_block_connector_contact/example/example_0061/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit T Cobbler Plus](summary.svg)](summary.svg)
<!-- atlas-category:end -->

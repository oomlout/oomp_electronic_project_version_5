<!-- atlas-category:start -->
# SPI · AS726x Spectral

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0428 · f4dbc1

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_as7262_breakout_pcb_as726x_spectral_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 27.94 × 25.4 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | AT25SF041-SSHD-B | 2 → SPIF_MISO, 5 → SPIF_MOSI, 6 → SPIF_SCK | Signal names on the same device | [B11](../../../functional_block_memory_flash/example/example_0032/README.md) |
| U2 | AS7262-BLGT | 3 → SPIF_SCK, 4 → SPIF_MOSI, 5 → SPIF_MISO | Signal names on the same device | [B5](../../../functional_block_sensor_optical_as726x/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on AS726x Spectral](summary.svg)](summary.svg)
<!-- atlas-category:end -->

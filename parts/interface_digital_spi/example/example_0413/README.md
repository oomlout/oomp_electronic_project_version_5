<!-- atlas-category:start -->
# SPI · Adafruit Radio Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0413 · efe402

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_adafruit_adafruit_radio_feather_wing_pcb_adafruit_radio_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_radio_shield_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_radio_feather_wing_pcb_adafruit_radio_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 50.8 × 22.86 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| MS1 | FEATHERWING_NOHOLES | 11 → SCK, 12 → MOSI, 13 → MISO | Signal names on the same connector | [B5](../../../functional_block_connector_feather/example/example_0031/README.md) |
| U4 | RFM69/9x | 10P → MISO, 11P → MOSI, 12P → SCK | Signal names on the same device | [B3](../../../functional_block_communication_radio/example/example_0007/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on Adafruit Radio Feather Wing](summary.svg)](summary.svg)
<!-- atlas-category:end -->

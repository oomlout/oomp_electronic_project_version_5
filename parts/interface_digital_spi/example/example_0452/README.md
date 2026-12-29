<!-- atlas-category:start -->
# SPI · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0452 · b15559

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 73.025 × 74 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATSAMD21G18A-MU | 25 → D15_WINC_MOSI, 26 → D16_WINC_SCK, 28 → D17_WINC_MISO | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller/example/example_0009/README.md) |
| IC5 | ATWINC1500-MR210PB | 15 → D15_WINC_MOSI, 17 → D17_WINC_MISO, 18 → D16_WINC_SCK | Signal names on the same device | [B10](../../../functional_block_radio_wifi/example/example_0004/README.md) |
| IC6 | RFM9XW | 2 → D17_WINC_MISO, 3 → D15_WINC_MOSI, 4 → D16_WINC_SCK | Signal names on the same device | [B11](../../../functional_block_radio_lora/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on CO2-Ampel-Pro_v12](summary.svg)](summary.svg)
<!-- atlas-category:end -->

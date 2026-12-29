<!-- atlas-category:start -->
# SPI · PoE to USB-C PD adapter

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0448 · 2579e6

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_poe_usb_c_pd_converter_antmicro_poe_to_usbc_pd_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 112 × 56 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J5 | Tag-Connect_TC2050-IDC-NL_2x5_P1.27mm | 4 → /Main Power Stage/FLASH_SCK, 6 → /Main Power Stage/FLASH_MISO, 8 → /Main Power Stage/FLASH_MOSI | Signal names on the same connector | [B8](../../../functional_block_memory_flash_spi/example/example_0008/README.md) |
| U8 | 74CBTLV3257_VQFN | 7 → /Main Power Stage/FLASH_MOSI, 9 → /Main Power Stage/FLASH_SCK, 10 → /Main Power Stage/TPS_SCK, 11 → /Main Power Stage/FTDI_SCK, 12 → /Main Power Stage/FLASH_MISO | Signal names on the same device | [B8](../../../functional_block_memory_flash_spi/example/example_0008/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on PoE to USB-C PD adapter](summary.svg)](summary.svg)
<!-- atlas-category:end -->

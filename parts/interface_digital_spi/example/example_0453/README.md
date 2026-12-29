<!-- atlas-category:start -->
# SPI · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [SPI](../../README.md)

interface_digital_spi · example_0453 · dce910

A clock and one or two data lines move serial data. Check chip select and read or write direction.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52 × 52 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC4 | ATMEGA32U4-MU | 9 → SCK, 10 → MOSI, 11 → MISO | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |
| ISP0 | ISP | SCK → SCK, MISO → MISO, MOSI → MOSI | Signal names on the same device | [B12](../../../functional_block_programming_debug_port/example/example_0064/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![SPI on HDMI-Display_v11](summary.svg)](summary.svg)
<!-- atlas-category:end -->

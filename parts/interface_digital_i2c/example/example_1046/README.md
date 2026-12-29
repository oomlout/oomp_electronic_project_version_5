<!-- atlas-category:start -->
# I²C · HDMI-Display_v11

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1046 · dce910

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/README.md) · [Board pattern](../../../board_pattern_display_hdmi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_hdmi_adapter_hdmi_display_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 52 × 52 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| HDMI0 | HDMI-A | 15 → DDC_SCL, 16 → DDC_SDA | Signal names on the same connector | [B1](../../../functional_block_connector_hdmi/example/example_0008/README.md) |
| IC2 | 24LC02B | 1 → DDC_SCL, 3 → DDC_SDA | Signal names on the same device | [B3](../../../functional_block_memory_eeprom/example/example_0031/README.md) |
| IC4 | ATMEGA32U4-MU | 18 → SCL, 19 → SDA | Signal names on the same device | [B6](../../../functional_block_controller_microcontroller/example/example_0010/README.md) |
| RPI0 | MA08-2 | 3 → LV_SDA, 5 → LV_SCL | Signal names on the same connector | [B10](../../../functional_block_connector_header_power_data/example/example_0055/README.md) |
| T6 | BSS138PS | 1 → LV_SCL, 3 → SDA, 4 → LV_SDA, 6 → SCL | Signal names on the same device | [B9](../../../functional_block_interface_level_translation/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on HDMI-Display_v11](summary.svg)](summary.svg)
<!-- atlas-category:end -->

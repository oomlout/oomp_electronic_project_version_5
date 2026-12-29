<!-- atlas-category:start -->
# I²C · USB-C Power Delivery Adapter

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_1033 · 34464a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_antmicro_usb_c_power_adapter_usb_c_power_adapter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 21.8862 × 52.4806 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J2 | JST_SH_1x4_SM04B-SRSS-TB-LF-SN | 3 → /USB PD/SDA, 4 → /USB PD/SCL | Signal names on the same connector | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0205/README.md) |
| U1 | STUSB4500_QFN | 7 → /USB PD/SCL, 8 → /USB PD/SDA | Signal names on the same device | [B2](../../../functional_block_power_supply_usb_pd/example/example_0001/README.md) |
| U6 | TPD4E02B04DQA | 2 → /USB PD/SCL, 4 → /USB PD/SDA, 7 → /USB PD/SDA, 9 → /USB PD/SCL | Signal names on the same device | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0205/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on USB-C Power Delivery Adapter](summary.svg)](summary.svg)
<!-- atlas-category:end -->

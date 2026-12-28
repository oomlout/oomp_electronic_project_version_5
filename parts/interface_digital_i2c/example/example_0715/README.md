<!-- atlas-category:start -->
# I²C · Spark Fun STUSB4500 USB PD

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0715 · b2418a

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/README.md) · [Board pattern](../../../board_pattern_power_converter_usb_pd/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_power_delivery_board_usb_c_spark_fun_stusb4500_usb_pd_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 35.56 × 33.02 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J3 | CONN_06NO_SILK_NO_POP | 1 → SCL, 2 → SDA | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0146/README.md) |
| J4 | QWIIC | 3 → SDA, 4 → SCL | Signal names on the same connector | [B6](../../../functional_block_connector_i2c_qwiic/example/example_0146/README.md) |
| U1 | STUSB4500 | P$7 → SCL, P$8 → SDA | Signal names on the same device | [B1](../../../functional_block_communication_usb_pd_stusb4500/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Spark Fun STUSB4500 USB PD](summary.svg)](summary.svg)
<!-- atlas-category:end -->

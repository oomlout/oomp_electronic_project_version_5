<!-- atlas-category:start -->
# I²C · F9 P Carrier Board

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0808 · c66d18

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/README.md) · [Board pattern](../../../board_pattern_adapter_carrier/example/example_0014/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_gnss_f9_p_carrier_board_f9_p_carrier_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 56.896 × 66.04 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J10 | CONN_12NO_SILK | 7 → SCL/SCK, 8 → SDA/!CS! | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0160/README.md) |
| J5 | QWIIC_RIGHT_ANGLE | 3 → SDA/!CS!, 4 → SCL/SCK | Signal names on the same connector | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0160/README.md) |
| J6 | MICROMOD-2222-C | 12 → SDA/!CS!, 14 → SCL/SCK, 55 → SDA/!CS!, 57 → SCL/SCK | Signal names on the same connector | [B42](../../../functional_block_connector_socket_micromod/example/example_0009/README.md) |
| R12 | 33 | P7 → SDA/!CS!, P8 → SCL/SCK | Signal names on the same device | [B4](../../../functional_block_configuration_resistor_network/example/example_0366/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on F9 P Carrier Board](summary.svg)](summary.svg)
<!-- atlas-category:end -->

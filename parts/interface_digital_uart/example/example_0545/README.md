<!-- atlas-category:start -->
# UART · CO2-Ampel-Pro_v12

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [UART](../../README.md)

interface_digital_uart · example_0545 · b15559

TX and RX carry serial data. Check whose perspective the pin names use.

[Board overview](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/README.md) · [Board pattern](../../../board_pattern_sensor_environmental_carbon_dioxide/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_co2_ampel_co2_ampel_pro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 73.025 × 74 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC1 | ATSAMD21G18A-MU | 37 → D19_WINC_TX, 38 → D18_WINC_RX | Signal names on the same device | [B1](../../../functional_block_controller_microcontroller/example/example_0009/README.md) |
| IC5 | ATWINC1500-MR210PB | 14 → D18_WINC_RX, 19 → D19_WINC_TX | Signal names on the same device | [B10](../../../functional_block_radio_wifi/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![UART on CO2-Ampel-Pro_v12](summary.svg)](summary.svg)
<!-- atlas-category:end -->

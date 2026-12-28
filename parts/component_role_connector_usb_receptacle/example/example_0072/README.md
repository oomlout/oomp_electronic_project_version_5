<!-- atlas-category:start -->
# USB receptacle · Spark Fun LTE GNSS Breakout SARA R510 M8 S

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB receptacle](../../README.md)

component_role_connector_usb_receptacle · example_0072 · 3c01c2

Provides the physical USB connection.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_lte_gnss_breakout_sara_r510_m8_s_spark_fun_lte_gnss_breakout_sara_r510_m8_s_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB receptacle principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| J1 | USB_C_4-LAYER_PADS | A5 → N$10, A6 → USB_D+, A7 → USB_D-, B5 → N$11, B6 → USB_D+, B7 → USB_D-, GND → GND, GND2 → GND, VBUS1 → N$19, VBUS2 → N$19 | USB connector candidate with data pair | [B1](../../../functional_block_connector_usb/example/example_0231/README.md) |
| J2 | USB_C_4-LAYER_PADS | A5 → N$5, A6 → USB_2_D+, A7 → USB_2_D-, B5 → N$9, B6 → USB_2_D+, B7 → USB_2_D-, GND → GND, GND2 → GND, VBUS1 → N$13, VBUS2 → N$13 | USB connector candidate with data pair | [B2](../../../functional_block_connector_usb/example/example_0232/README.md) |
| J3 | USB_C_4-LAYER_PADS | A5 → N$14, A6 → SARA_USB_D+, A7 → SARA_USB_D-, B5 → N$17, B6 → SARA_USB_D+, B7 → SARA_USB_D-, GND → GND, GND2 → GND, VBUS1 → N$18, VBUS2 → N$18 | USB connector candidate with data pair | [B3](../../../functional_block_connector_usb/example/example_0233/README.md) |

Verify the connector pinout and distinguish data from power-only use. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

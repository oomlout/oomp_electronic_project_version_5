<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Digi XBee Arduino Shield Qwiic

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0086 · 1ac96f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/README.md) · [Board pattern](../../../board_pattern_shield_xbee/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 4.7k | 1 → 3.3V, 2 → N$7 | Only D2 and R11 share N$7 | [B5](../../../functional_block_indicator_status_power/example/example_0176/README.md) |
| R12 | 2.2k | 1 → D5/ASSOCIATE, 2 → N$12 | Only D3 and R12 share N$12 | [B3](../../../functional_block_indicator_activity/example/example_0407/README.md) |
| R2 | 2.2k | 1 → D10/RSSI_PWM, 2 → N$2 | Only D4 and R2 share N$2 | [B6](../../../functional_block_indicator_activity/example/example_0409/README.md) |
| R10 | 330 | 1 → D4/SPI_PICO, 2 → N$4 | Only D6 and R10 share N$4 | [B4](../../../functional_block_indicator_activity/example/example_0408/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

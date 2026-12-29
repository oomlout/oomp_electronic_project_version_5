<!-- pattern-examples:start -->
# Adafruit Feather M0 Wi Fi · example_0004

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=48b7ab)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/oomp_normalized/presentation/module_square.svg" width="540" alt="48b7ab modules">](../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/README.md#inside-the-board)

Source · adafruit · 48b7ab · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_m0_wi_fi_winc1500_pcb_adafruit_feather_m0_wi_fi_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal network](../../../../navigation/functional_block/clock/crystal_network/README.md) | X2 · 32.768 | [B1](../../../functional_block_clock_crystal_network/example/example_0006/README.md) |
| [Voltage sense](../../../../navigation/functional_block/battery/voltage_sense/README.md) | R3 · 100k | [B2](../../../functional_block_battery_voltage_sense/example/example_0002/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C3 | [B3](../../../functional_block_battery_charger/example/example_0009/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | GREEN · ORANGE + 2 more | [B4](../../../functional_block_indicator_activity/example/example_0106/README.md), [B5](../../../functional_block_indicator_activity/example/example_0227/README.md), [B6](../../../functional_block_indicator_activity/example/example_0119/README.md), [B7](../../../functional_block_indicator_activity/example/example_0107/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21g18qfn/README.md) | U$4 · ATSAMD21G18_QFN | [B8](../../../functional_block_controller_microcontroller_atsamd21g18qfn/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Output bypass C7 · Output bypass C8 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0038/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C14 · 1uF | [B10](../../../functional_block_analog_capacitor/example/example_0175/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBR120 | [B11](../../../functional_block_analog_diode/example/example_0206/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/wifi/README.md) | X4 · ATWINC1500_MR210PA | [B12](../../../functional_block_communication_radio_wifi/example/example_0001/README.md) |
| [Pulldown](../../../../navigation/functional_block/configuration/pulldown/README.md) | 2 × 100k | [B13](../../../functional_block_configuration_pulldown/example/example_0003/README.md), [B14](../../../functional_block_configuration_pulldown/example/example_0004/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B15](../../../functional_block_connector_battery/example/example_0013/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP3 · 12 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_0420/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_0408/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · microUSB | [B18](../../../functional_block_connector_usb/example/example_0057/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 10uF | [B19](../../../functional_block_power_supply_bypass/example/example_0577/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10µF | [B20](../../../functional_block_power_supply_bypass/example/example_0579/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R1 · 100k | [B21](../../../functional_block_power_supply_enable/example/example_0007/README.md) |
| [Debug bias](../../../../navigation/functional_block/programming/debug_bias/README.md) | R11 · 1K | [B22](../../../functional_block_programming_debug_bias/example/example_0002/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW1 · SPST_TACT-KMR2 | [B23](../../../functional_block_programming_reset/example/example_0034/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TESTPOINTROUND1.5MM | [B24](../../../functional_block_test_contact/example/example_0358/README.md), [B25](../../../functional_block_test_contact/example/example_0359/README.md) |
<!-- pattern-examples:end -->

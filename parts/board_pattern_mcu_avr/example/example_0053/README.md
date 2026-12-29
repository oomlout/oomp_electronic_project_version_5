<!-- pattern-examples:start -->
# Adafruit Feather 32u4 RFMxx · example_0053

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2c3a7)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d2c3a7 modules">](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/README.md#inside-the-board)

Source · adafruit · d2c3a7 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_32u4_rfm_lo_ra_pcb_adafruit_feather_32u4_rfmxx_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Usb filter](../../../../navigation/functional_block/communication/usb_filter/README.md) | X3 · microUSB | [B1](../../../functional_block_communication_usb_filter/example/example_0007/README.md) |
| [Voltage sense](../../../../navigation/functional_block/battery/voltage_sense/README.md) | R3 · 100k | [B2](../../../functional_block_battery_voltage_sense/example/example_0010/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C3 | [B3](../../../functional_block_battery_charger/example/example_0011/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B4](../../../functional_block_indicator_activity/example/example_0227/README.md), [B5](../../../functional_block_indicator_activity/example/example_0124/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) | IC1 · ATMEGA32U4-MU<br>Local bypass C9 | [B6](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0008/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3<br>Output bypass C7 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0042/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C14 · 1uF | [B8](../../../functional_block_analog_capacitor/example/example_0175/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · MBR120 | [B9](../../../functional_block_analog_diode/example/example_0206/README.md) |
| [Resonator](../../../../navigation/functional_block/clock/resonator/README.md) | Y1 · 8MHz | [B10](../../../functional_block_clock_resonator/example/example_0006/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/README.md) | U4 · RFM69HCW_SMT<br>Local bypass C1 (inferred) | [B11](../../../functional_block_communication_radio/example/example_0006/README.md), [B19](../../../functional_block_power_supply_bypass/example/example_0577/README.md) |
| [Pullup](../../../../navigation/functional_block/configuration/pullup/README.md) | R1 · 100k | [B12](../../../functional_block_configuration_pullup/example/example_0026/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/unclassified/header/README.md) | ANT0 · 1 pads | [B13](../../../functional_block_connector_antenna/example/example_0010/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | X2 · uFL | [B14](../../../functional_block_connector_antenna/example/example_0011/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B15](../../../functional_block_connector_battery/example/example_0013/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP3 · 12 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_0439/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_1073/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP4 · 2 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_1074/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10µF | [B20](../../../functional_block_power_supply_bypass/example/example_0579/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R9 · 100k | [B21](../../../functional_block_power_supply_enable/example/example_0007/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | SW1 · SPST_TACT-KMR2 | [B22](../../../functional_block_programming_reset/example/example_0033/README.md) |
<!-- pattern-examples:end -->

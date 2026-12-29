<!-- pattern-examples:start -->
# Adafruit Feather 32u4 FONA · example_0037

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8b2f51)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8b2f51 modules">](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/README.md#inside-the-board)

Source · adafruit · 8b2f51 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_32u4_fona_pcb_adafruit_feather_32u4_fona_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0017/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 2 more | [B2](../../../functional_block_indicator_activity/example/example_0191/README.md), [B3](../../../functional_block_indicator_activity/example/example_0192/README.md), [B4](../../../functional_block_indicator_activity/example/example_0193/README.md), [B5](../../../functional_block_indicator_activity/example/example_0194/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) | IC1 · ATMEGA32U4-MU<br>Local bypass C9 | [B6](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0006/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3K<br>Output bypass C7 · Output bypass C8 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0027/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 10uF · 1uF | [B8](../../../functional_block_analog_capacitor/example/example_0293/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0294/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 4 × 1N4148 · MBR120 + 2 more | [B10](../../../functional_block_analog_diode/example/example_0163/README.md), [B11](../../../functional_block_analog_diode/example/example_0164/README.md), [B12](../../../functional_block_analog_diode/example/example_0165/README.md), [B13](../../../functional_block_analog_diode/example/example_0166/README.md), [B14](../../../functional_block_analog_diode/example/example_0167/README.md), [B15](../../../functional_block_analog_diode/example/example_0168/README.md), [B16](../../../functional_block_analog_diode/example/example_0169/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100k · DNP | [B17](../../../functional_block_analog_rail_bias/example/example_0390/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0391/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 22 | [B19](../../../functional_block_analog_resistor/example/example_0205/README.md), [B20](../../../functional_block_analog_resistor/example/example_0206/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 8MHz | [B21](../../../functional_block_clock_crystal/example/example_0040/README.md) |
| [Cellular](../../../../navigation/functional_block/communication/cellular/sim800/README.md) | U1 · SIM800H/L<br>Local bypass C2 (inferred) · Local bypass C5 (inferred) | [B22](../../../functional_block_communication_cellular_sim800/example/example_0001/README.md), [B38](../../../functional_block_power_supply_bypass/example/example_0510/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_0507/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B23](../../../functional_block_configuration_strap/example/example_0199/README.md) |
| [Antenna](../../../../navigation/functional_block/connector/antenna/README.md) | ANT_2450AT18B100 · uFL | [B24](../../../functional_block_connector_antenna/example/example_0007/README.md), [B25](../../../functional_block_connector_antenna/example/example_0008/README.md) |
| [Microphone pair](../../../../navigation/functional_block/connector/unclassified/header/2_mm/README.md) | 2 × 2 pads · 2 mm | [B26](../../../functional_block_connector_contact/example/example_0053/README.md), [B27](../../../functional_block_connector_contact/example/example_0054/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 12 pads · 2.54 mm · 16 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_0692/README.md), [B29](../../../functional_block_connector_header/example/example_0693/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B30](../../../functional_block_connector_jst/example/example_0035/README.md) |
| [Sim](../../../../navigation/functional_block/connector/sim/README.md) | X2 · 4UCON 20217 | [B31](../../../functional_block_connector_sim/example/example_0003/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · microUSB | [B32](../../../functional_block_connector_usb/example/example_0097/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · SPST_TACT-KMR2 | [B33](../../../functional_block_input_switch/example/example_0234/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 100uF · 10µF | [B34](../../../functional_block_power_supply_bypass/example/example_0506/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0508/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10µF | [B37](../../../functional_block_power_supply_bypass/example/example_0509/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TESTPOINTROUND1.5MM | [B39](../../../functional_block_test_contact/example/example_0252/README.md) |
<!-- pattern-examples:end -->

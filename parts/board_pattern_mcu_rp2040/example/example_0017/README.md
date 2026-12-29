<!-- pattern-examples:start -->
# Adafruit Feather RP2040 Prop Maker · example_0017

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ef9673)

[<img src="../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ef9673 modules">](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/README.md#inside-the-board)

Source · adafruit · ef9673 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_rp2040_prop_maker_feather_pcb_adafruit_feather_rp2040_prop_maker_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0032/README.md) |
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC2 · 74AHCT1G125DCK | [B2](../../../functional_block_logic_buffer/example/example_0023/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0066/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B4](../../../functional_block_indicator_activity/example/example_0328/README.md), [B5](../../../functional_block_indicator_activity/example/example_0329/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R14 · 10K | [B6](../../../functional_block_communication_i2c_pullups/example/example_0078/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | IC1 · RP2040_QFN56<br>Local bypass C18 · Local bypass C6 · Local bypass C7 · Local bypass C8 | [B7](../../../functional_block_controller_microcontroller_rp2040/example/example_0016/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Output bypass C15 · Output bypass C4 | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0008/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3dh/README.md) | IC4 · LIS3DH | [B9](../../../functional_block_sensor_motion_lis3dh/example/example_0011/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10uF/16V · 2 × 220pF + 2 more | [B10](../../../functional_block_analog_capacitor/example/example_0538/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0539/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0540/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0541/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0542/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0543/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0544/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 1N4148 · PMEG2020AEA | [B17](../../../functional_block_analog_diode/example/example_0280/README.md), [B18](../../../functional_block_analog_diode/example/example_0095/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 2 × 5.1K + 1 more | [B19](../../../functional_block_analog_rail_bias/example/example_0656/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0242/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0243/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_0244/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_0245/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K · 100K + 2 more | [B24](../../../functional_block_analog_resistor/example/example_0324/README.md), [B25](../../../functional_block_analog_resistor/example/example_0138/README.md), [B26](../../../functional_block_analog_resistor/example/example_0325/README.md), [B27](../../../functional_block_analog_resistor/example/example_0326/README.md), [B28](../../../functional_block_analog_resistor/example/example_0327/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | AO3401 · C20917 + 1 more | [B29](../../../functional_block_analog_transistor/example/example_0081/README.md), [B30](../../../functional_block_analog_transistor/example/example_0082/README.md), [B31](../../../functional_block_analog_transistor/example/example_0019/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/README.md) | U4 · MAX98357A | [B32](../../../functional_block_audio_amplifier/example/example_0034/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz/12pF | [B33](../../../functional_block_clock_crystal/example/example_0061/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/series_resistor/README.md) | 2 × 22 ohm | [B34](../../../functional_block_communication_usb_series_resistor/example/example_0005/README.md), [B35](../../../functional_block_communication_usb_series_resistor/example/example_0006/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SOLDERJUMPER_2WAY · SOLDERJUMPER_CLOSED | [B36](../../../functional_block_configuration_strap/example/example_0372/README.md), [B37](../../../functional_block_configuration_strap/example/example_0373/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | SERVO0 · 3 pads · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_1189/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B39](../../../functional_block_connector_header/example/example_1257/README.md) |
| [Prop outputs header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | OUTPUTS0 · 6 pads · 2.54 mm | [B40](../../../functional_block_connector_header/example/example_1190/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B41](../../../functional_block_connector_jst/example/example_0009/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB Type C | [B42](../../../functional_block_connector_usb/example/example_0055/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B_SK6805_1515 | [B43](../../../functional_block_indicator_status/example/example_0136/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × RKB2 | [B44](../../../functional_block_input_switch/example/example_0391/README.md), [B45](../../../functional_block_input_switch/example/example_0392/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/qspi/README.md) | U1 · 8MB QSPI | [B46](../../../functional_block_memory_flash_qspi/example/example_0002/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 4 × 0.1uF · 3 × 1uF/25V + 1 more | [B47](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B49](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B50](../../../functional_block_power_supply_bypass/example/example_0155/README.md), [B52](../../../functional_block_power_supply_bypass/example/example_0759/README.md), [B53](../../../functional_block_power_supply_bypass/example/example_0760/README.md), [B54](../../../functional_block_power_supply_bypass/example/example_0760/README.md), [B55](../../../functional_block_power_supply_bypass/example/example_0760/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C20 · 10uF/16V | [B51](../../../functional_block_power_supply_bypass/example/example_0758/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | 2 × Ferrite | [B56](../../../functional_block_power_supply_ferrite/example/example_0107/README.md), [B57](../../../functional_block_power_supply_ferrite/example/example_0108/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B58](../../../functional_block_programming_reset_bias/example/example_0010/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPB1,27 · TESTPOINTROUND1.5MMNO | [B59](../../../functional_block_test_contact/example/example_0051/README.md), [B60](../../../functional_block_test_contact/example/example_0140/README.md), [B61](../../../functional_block_test_contact/example/example_0141/README.md) |
<!-- pattern-examples:end -->

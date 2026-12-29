<!-- pattern-examples:start -->
# Adafruit Feather n RF52840 Sense · example_0001

[board_pattern_mcu_nrf52](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=09ee16)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/oomp_normalized/presentation/module_square.svg" width="540" alt="09ee16 modules">](../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/README.md#inside-the-board)

Source · adafruit · 09ee16 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_n_rf52840_sense_pcb_adafruit_feather_n_rf52840_sense_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C9 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0013/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0739/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 100K · 4.7K | [B2](../../../functional_block_configuration_resistor_network/example/example_0011/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0012/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B4](../../../functional_block_indicator_activity/example/example_0160/README.md), [B5](../../../functional_block_indicator_activity/example/example_0119/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/mdbt50/README.md) | MDBT1 · MDBT50 | [B6](../../../functional_block_controller_module_mdbt50/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112(3.3V)<br>Output bypass C5 (inferred) | [B7](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0002/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_0748/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp280/README.md) | U5 · BMP280 | [B8](../../../functional_block_sensor_environmental_bmp280/example/example_0001/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/sht30/README.md) | U4 · SHT30 | [B9](../../../functional_block_sensor_environmental_sht30/example/example_0001/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3mdl/README.md) | IC3 · LIS3MDL<br>Local bypass C1 (inferred) | [B10](../../../functional_block_sensor_motion_lis3mdl/example/example_0002/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_0633/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm6ds33/README.md) | IC1 · LSM6DS33 | [B11](../../../functional_block_sensor_motion_lsm6ds33/example/example_0001/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/apds9960/README.md) | U1 · APDS-9960<br>Local bypass C8 | [B12](../../../functional_block_sensor_optical_apds9960/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 10uF | [B13](../../../functional_block_analog_capacitor/example/example_0134/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0019/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0534/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBR054 | [B16](../../../functional_block_analog_diode/example/example_0175/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 22 | [B17](../../../functional_block_analog_resistor/example/example_0050/README.md), [B18](../../../functional_block_analog_resistor/example/example_0051/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG2305 | [B19](../../../functional_block_analog_transistor/example/example_0002/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | IC4 · MIC_PDM | [B20](../../../functional_block_audio_microphone/example/example_0001/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | MS1 · 30 pads | [B21](../../../functional_block_connector_feather/example/example_0001/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X2 · 2 pads · 2 mm | [B22](../../../functional_block_connector_jst/example/example_0001/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · 4u20329 | [B23](../../../functional_block_connector_usb/example/example_0003/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | BLUE · WS2812B3535 | [B24](../../../functional_block_indicator_status/example/example_0103/README.md), [B25](../../../functional_block_indicator_status/example/example_0104/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B26](../../../functional_block_input_switch/example/example_0192/README.md), [B27](../../../functional_block_input_switch/example/example_0385/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | IC2 · GD25Q16 | [B28](../../../functional_block_memory_flash/example/example_0030/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 1uF | [B30](../../../functional_block_power_supply_bypass/example/example_0633/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0633/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_0770/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10uF | [B33](../../../functional_block_power_supply_bypass/example/example_0737/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · DNP | [B36](../../../functional_block_power_supply_inductor/example/example_0022/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TPTP10R · 2 × TPTP12R | [B37](../../../functional_block_test_contact/example/example_0405/README.md), [B38](../../../functional_block_test_contact/example/example_0407/README.md), [B39](../../../functional_block_test_contact/example/example_0399/README.md), [B40](../../../functional_block_test_contact/example/example_0400/README.md), [B41](../../../functional_block_test_contact/example/example_0401/README.md) |
<!-- pattern-examples:end -->

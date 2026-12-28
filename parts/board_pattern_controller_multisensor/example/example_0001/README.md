<!-- pattern-examples:start -->
# Adafruit CLUE n RF52840 Express · example_0001

[board_pattern_controller_multisensor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=60de65)

[<img src="../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/oomp_normalized/presentation/module_square.svg" width="540" alt="60de65 modules">](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/README.md#inside-the-board)

Source · adafruit · 60de65 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_clue_pcb_adafruit_clue_n_rf52840_express_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0077/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · RED | [B2](../../../functional_block_indicator_activity/example/example_0137/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 4.7K | [B3](../../../functional_block_communication_i2c_pullups/example/example_0034/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/nrf52840/README.md) | MDBT1 · MDBT50 | [B4](../../../functional_block_controller_module_nrf52840/example/example_0001/README.md) |
| [Panel](../../../../navigation/functional_block/display/panel/st778913/README.md) | DISPLAY2 · DISP_LCD_ST7789_1.3IN | [B5](../../../functional_block_display_panel_st778913/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112(3.3V)<br>Output bypass C3 · Output bypass C5 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0020/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp280/README.md) | U4 · BMP280 | [B7](../../../functional_block_sensor_environmental_bmp280/example/example_0003/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/sht30/README.md) | U1 · SHT30 | [B8](../../../functional_block_sensor_environmental_sht30/example/example_0002/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3mdl/README.md) | IC3 · LIS3MDL<br>Local bypass C14 (inferred) | [B9](../../../functional_block_sensor_motion_lis3mdl/example/example_0003/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_0633/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm6ds33/README.md) | IC1 · LSM6DS33 | [B10](../../../functional_block_sensor_motion_lsm6ds33/example/example_0002/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/apds9960/README.md) | U3 · APDS-9960 | [B11](../../../functional_block_sensor_optical_apds9960/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B12](../../../functional_block_analog_capacitor/example/example_0019/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0534/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × MBR120 · 1N4148 | [B14](../../../functional_block_analog_diode/example/example_0110/README.md), [B15](../../../functional_block_analog_diode/example/example_0133/README.md), [B16](../../../functional_block_analog_diode/example/example_0111/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 1Mohm · 2 × 10K | [B17](../../../functional_block_analog_rail_bias/example/example_0279/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0449/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0280/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0281/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0282/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10 · 2 × 22 | [B22](../../../functional_block_analog_resistor/example/example_0165/README.md), [B23](../../../functional_block_analog_resistor/example/example_0166/README.md), [B24](../../../functional_block_analog_resistor/example/example_0050/README.md), [B25](../../../functional_block_analog_resistor/example/example_0051/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2 × BSS138 | [B26](../../../functional_block_analog_transistor/example/example_0026/README.md), [B27](../../../functional_block_analog_transistor/example/example_0027/README.md) |
| [Buzzer](../../../../navigation/functional_block/audio/buzzer/README.md) | SP1 · SPEAKER_BUZZER5MM | [B28](../../../functional_block_audio_buzzer/example/example_0002/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | IC4 · MIC_PDM | [B29](../../../functional_block_audio_microphone/example/example_0001/README.md) |
| [Microbit](../../../../navigation/functional_block/connector/card_edge/microbit/README.md) | MB1 · MICRO:BIT_EDGE | [B30](../../../functional_block_connector_card_edge_microbit/example/example_0001/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X3 · 2 pads · 2 mm | [B31](../../../functional_block_connector_contact/example/example_0040/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X1 · 4u20329 | [B32](../../../functional_block_connector_usb/example/example_0071/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | 2 × L130-5780001400001 | [B33](../../../functional_block_indicator_status/example/example_0138/README.md), [B34](../../../functional_block_indicator_status/example/example_0138/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × 6mm · KMR2 | [B35](../../../functional_block_input_switch/example/example_0160/README.md), [B36](../../../functional_block_input_switch/example/example_0161/README.md), [B37](../../../functional_block_input_switch/example/example_0162/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | LED1 · WS2812B3535 | [B38](../../../functional_block_lighting_addressable_led_ws2812/example/example_0014/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | IC2 · GD25Q16<br>Local bypass C13 (inferred) · Local bypass C4 (inferred) | [B39](../../../functional_block_memory_flash/example/example_0017/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0748/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0633/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B40](../../../functional_block_power_supply_bypass/example/example_0633/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0748/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10uF | [B44](../../../functional_block_power_supply_bypass/example/example_0737/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C9 · 10uF | [B46](../../../functional_block_power_supply_bypass/example/example_0739/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · DNP | [B47](../../../functional_block_power_supply_inductor/example/example_0022/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TESTPOINTROUND1.5MM | [B48](../../../functional_block_test_contact/example/example_0359/README.md), [B49](../../../functional_block_test_contact/example/example_0358/README.md), [B50](../../../functional_block_test_contact/example/example_0169/README.md) |
<!-- pattern-examples:end -->

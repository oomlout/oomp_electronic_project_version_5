<!-- pattern-examples:start -->
# Adafruit Circuit Playground Express · example_0018

[board_pattern_mcu_samd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c074e0)

[<img src="../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c074e0 modules">](../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/README.md#inside-the-board)

Source · adafruit · c074e0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_circuit_playground_express_pcb_adafruit_circuit_playground_express_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Thermistor](../../../../navigation/functional_block/sensor/thermistor/README.md) | THM1 · THERM | [B1](../../../functional_block_sensor_thermistor/example/example_0002/README.md) |
| [Light](../../../../navigation/functional_block/sensor/light/README.md) | U2 · ALS-PT19-315C | [B2](../../../functional_block_sensor_light/example/example_0007/README.md) |
| [Sew tabs](../../../../navigation/functional_block/connector/sew_tab/README.md) | D6 · SEWTAP-ALLIGATOR | [B3](../../../functional_block_connector_sew_tab/example/example_0018/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | PWR0 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0112/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | L0 · RED | [B5](../../../functional_block_indicator_activity/example/example_0278/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 10k | [B6](../../../functional_block_communication_i2c_pullups/example/example_0066/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21g18mu/README.md) | U$5 · ATSAMD21G18MU | [B7](../../../functional_block_controller_microcontroller_atsamd21g18mu/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3<br>Input bypass C4 · Input bypass C5 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0053/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3dh/README.md) | IC4 · LIS3DH | [B9](../../../functional_block_sensor_motion_lis3dh/example/example_0009/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 1uF | [B10](../../../functional_block_analog_capacitor/example/example_0441/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0442/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × MBR120 | [B12](../../../functional_block_analog_diode/example/example_0254/README.md), [B13](../../../functional_block_analog_diode/example/example_0255/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100 · 10K | [B14](../../../functional_block_analog_rail_bias/example/example_0560/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0561/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 100 · 47K | [B16](../../../functional_block_analog_resistor/example/example_0288/README.md), [B17](../../../functional_block_analog_resistor/example/example_0289/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · mmbt2222 | [B18](../../../functional_block_analog_transistor/example/example_0071/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/README.md) | IC2 · PAM8301 | [B19](../../../functional_block_audio_amplifier/example/example_0030/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | IC1 · MIC_PDM | [B20](../../../functional_block_audio_microphone/example/example_0016/README.md) |
| [Speaker](../../../../navigation/functional_block/audio/speaker/README.md) | SP1 · 7.5mm SPK | [B21](../../../functional_block_audio_speaker/example/example_0009/README.md) |
| [Jst](../../../../navigation/functional_block/connector/unclassified/jst/ph/2_mm/README.md) | BATT0 · 2 pads · 2 mm | [B22](../../../functional_block_connector_jst/example/example_0062/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | CN1 · MicroB USB | [B23](../../../functional_block_connector_usb/example/example_0138/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | 10 × WS2812B3535 · IR TX + 1 more | [B24](../../../functional_block_indicator_status/example/example_0312/README.md), [B25](../../../functional_block_indicator_status/example/example_0313/README.md), [B26](../../../functional_block_indicator_status/example/example_0314/README.md), [B27](../../../functional_block_indicator_status/example/example_0315/README.md), [B28](../../../functional_block_indicator_status/example/example_0316/README.md), [B29](../../../functional_block_indicator_status/example/example_0317/README.md), [B30](../../../functional_block_indicator_status/example/example_0318/README.md), [B31](../../../functional_block_indicator_status/example/example_0319/README.md), [B32](../../../functional_block_indicator_status/example/example_0320/README.md), [B33](../../../functional_block_indicator_status/example/example_0321/README.md), [B34](../../../functional_block_indicator_status/example/example_0322/README.md), [B35](../../../functional_block_indicator_status/example/example_0323/README.md) |
| [Infrared](../../../../navigation/functional_block/input/infrared/README.md) | U1 · VSOP383 | [B36](../../../functional_block_input_infrared/example/example_0003/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × EVQQ · EG1390 + 1 more | [B37](../../../functional_block_input_switch/example/example_0321/README.md), [B38](../../../functional_block_input_switch/example/example_0322/README.md), [B39](../../../functional_block_input_switch/example/example_0323/README.md), [B40](../../../functional_block_input_switch/example/example_0324/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/spi/README.md) | U4 · SPI FLASH | [B41](../../../functional_block_memory_flash_spi/example/example_0003/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 1uF · 10uF | [B42](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0752/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0752/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0752/README.md) |
| [Fuse](../../../../navigation/functional_block/protection/fuse/README.md) | F1 · 6V+ 500mA | [B46](../../../functional_block_protection_fuse/example/example_0013/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TESTPOINTROUND1.5MM | [B47](../../../functional_block_test_contact/example/example_0360/README.md), [B48](../../../functional_block_test_contact/example/example_0315/README.md), [B49](../../../functional_block_test_contact/example/example_0359/README.md) |
<!-- pattern-examples:end -->

<!-- pattern-examples:start -->
# Adafruit Circuit Playground · example_0030

[board_pattern_mcu_avr](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_circuit_playground_pcb_adafruit_circuit_playground_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6c20dd)

[<img src="../../../oomp_project_github_adafruit_adafruit_circuit_playground_pcb_adafruit_circuit_playground_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6c20dd modules">](../../../oomp_project_github_adafruit_adafruit_circuit_playground_pcb_adafruit_circuit_playground_current/README.md#inside-the-board)

Source · adafruit · 6c20dd · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_circuit_playground_pcb_adafruit_circuit_playground_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Thermistor](../../../../navigation/functional_block/sensor/thermistor/README.md) | THM1 · 10K | [B1](../../../functional_block_sensor_thermistor/example/example_0001/README.md) |
| [Light](../../../../navigation/functional_block/sensor/light/README.md) | U2 · ALS-PT19-315C | [B2](../../../functional_block_sensor_light/example/example_0002/README.md) |
| [Sew tabs](../../../../navigation/functional_block/connector/sew_tab/README.md) | D6 · SEWTAP-ALLIGATOR | [B3](../../../functional_block_connector_sew_tab/example/example_0008/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 1M | [B4](../../../functional_block_configuration_resistor_network/example/example_0118/README.md), [B5](../../../functional_block_configuration_resistor_network/example/example_0119/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | PWR0 · GREEN | [B6](../../../functional_block_indicator_status_power/example/example_0052/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | L0 · RED | [B7](../../../functional_block_indicator_activity/example/example_0154/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega32u4/README.md) | IC1 · ATMEGA32U4-MU<br>Local bypass C7 (inferred) | [B8](../../../functional_block_controller_microcontroller_atmega32u4/example/example_0005/README.md), [B52](../../../functional_block_power_supply_bypass/example/example_0442/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3<br>Input bypass C5 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0031/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3dh/README.md) | IC4 · LIS3DH | [B10](../../../functional_block_sensor_motion_lis3dh/example/example_0002/README.md) |
| [Amplifier](../../../../navigation/functional_block/analog/amplifier/README.md) | IC2 · LMV358MM | [B11](../../../functional_block_analog_amplifier/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 1uF | [B12](../../../functional_block_analog_capacitor/example/example_0205/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0206/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × SCHOTTKY (1A) · 1N4148 | [B14](../../../functional_block_analog_diode/example/example_0121/README.md), [B15](../../../functional_block_analog_diode/example/example_0122/README.md), [B16](../../../functional_block_analog_diode/example/example_0123/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K · 20K | [B17](../../../functional_block_analog_rail_bias/example/example_0296/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0297/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0298/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0299/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0300/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 22 · 100 + 2 more | [B22](../../../functional_block_analog_resistor/example/example_0169/README.md), [B23](../../../functional_block_analog_resistor/example/example_0170/README.md), [B24](../../../functional_block_analog_resistor/example/example_0171/README.md), [B25](../../../functional_block_analog_resistor/example/example_0172/README.md), [B26](../../../functional_block_analog_resistor/example/example_0173/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · MMBT2222 | [B27](../../../functional_block_analog_transistor/example/example_0029/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | U1 · SPW2430 | [B28](../../../functional_block_audio_microphone/example/example_0004/README.md) |
| [Speaker](../../../../navigation/functional_block/audio/speaker/README.md) | SP1 · 8MM | [B29](../../../functional_block_audio_speaker/example/example_0003/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 8MHz | [B30](../../../functional_block_clock_crystal/example/example_0029/README.md) |
| [Jst](../../../../navigation/functional_block/connector/unclassified/jst/ph/2_mm/README.md) | BATT0 · 2 pads · 2 mm | [B31](../../../functional_block_connector_jst/example/example_0026/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | CN1 · MicroB USB | [B32](../../../functional_block_connector_usb/example/example_0078/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | 10 × WS2812B3535 | [B33](../../../functional_block_indicator_status/example/example_0141/README.md), [B34](../../../functional_block_indicator_status/example/example_0142/README.md), [B35](../../../functional_block_indicator_status/example/example_0143/README.md), [B36](../../../functional_block_indicator_status/example/example_0144/README.md), [B37](../../../functional_block_indicator_status/example/example_0145/README.md), [B38](../../../functional_block_indicator_status/example/example_0146/README.md), [B39](../../../functional_block_indicator_status/example/example_0147/README.md), [B40](../../../functional_block_indicator_status/example/example_0148/README.md), [B41](../../../functional_block_indicator_status/example/example_0149/README.md), [B42](../../../functional_block_indicator_status/example/example_0150/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × EVQQ · EG1390 + 1 more | [B43](../../../functional_block_input_switch/example/example_0167/README.md), [B44](../../../functional_block_input_switch/example/example_0168/README.md), [B45](../../../functional_block_input_switch/example/example_0169/README.md), [B46](../../../functional_block_input_switch/example/example_0170/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B47](../../../functional_block_power_supply_bypass/example/example_0437/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 1uF · 10uF | [B48](../../../functional_block_power_supply_bypass/example/example_0438/README.md), [B49](../../../functional_block_power_supply_bypass/example/example_0439/README.md), [B50](../../../functional_block_power_supply_bypass/example/example_0440/README.md), [B51](../../../functional_block_power_supply_bypass/example/example_0441/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | MISO · MOSI + 2 more | [B53](../../../functional_block_test_contact/example/example_0177/README.md), [B54](../../../functional_block_test_contact/example/example_0178/README.md), [B55](../../../functional_block_test_contact/example/example_0179/README.md), [B56](../../../functional_block_test_contact/example/example_0180/README.md) |
<!-- pattern-examples:end -->

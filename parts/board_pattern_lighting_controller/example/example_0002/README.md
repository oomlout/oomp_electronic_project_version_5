<!-- pattern-examples:start -->
# Adafruit Eye Lights LED Glasses Driver · example_0002

[board_pattern_lighting_controller](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=848244)

[<img src="../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/oomp_normalized/presentation/module_square.svg" width="540" alt="848244 modules">](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/README.md#inside-the-board)

Source · adafruit · 848244 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_eye_lights_led_glasses_and_driver_pcb_adafruit_eye_lights_led_glasses_driver_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U3 · MCP73831T-2ACI/OT<br>Local bypass C9 (inferred) | [B1](../../../functional_block_battery_charger/example/example_0014/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_0739/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | X2 · USBC | [B2](../../../functional_block_connector_usb/example/example_0090/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0101/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R5 · 10K | [B4](../../../functional_block_configuration_resistor_network/example/example_0146/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B5](../../../functional_block_indicator_activity/example/example_0227/README.md), [B6](../../../functional_block_indicator_activity/example/example_0180/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B7](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0037/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/nrf52840/README.md) | MDBT1 · MDBT50 | [B8](../../../functional_block_controller_module_nrf52840/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112(3.3V)<br>Input bypass C7 · Output bypass C5 | [B9](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0025/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lis3dh/README.md) | IC4 · LIS3DH<br>Local bypass C3 · Local bypass C4 | [B10](../../../functional_block_sensor_motion_lis3dh/example/example_0005/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B11](../../../functional_block_analog_capacitor/example/example_0263/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0534/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBR120 | [B13](../../../functional_block_analog_diode/example/example_0132/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 100K | [B14](../../../functional_block_analog_rail_bias/example/example_0635/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0334/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0353/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0354/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 22 | [B18](../../../functional_block_analog_resistor/example/example_0050/README.md), [B19](../../../functional_block_analog_resistor/example/example_0051/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG2305 | [B20](../../../functional_block_analog_transistor/example/example_0037/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | IC1 · MIC_PDM_SPK0415 | [B21](../../../functional_block_audio_microphone/example/example_0006/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER | [B22](../../../functional_block_configuration_strap/example/example_0181/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X3 · 2 pads · 2 mm | [B23](../../../functional_block_connector_contact/example/example_0048/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/2_54_mm/README.md) | JP1 · 3 pads · 2.54 mm | [B24](../../../functional_block_connector_header_swd/example/example_0004/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | EG11 · KMR2 + 1 more | [B25](../../../functional_block_input_switch/example/example_0215/README.md), [B26](../../../functional_block_input_switch/example/example_0192/README.md), [B27](../../../functional_block_input_switch/example/example_0216/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | LED1 · WS2812B_SK6805_1515 | [B28](../../../functional_block_lighting_addressable_led_ws2812/example/example_0068/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | IC2 · GD25Q16<br>Local bypass C8 (inferred) | [B29](../../../functional_block_memory_flash/example/example_0017/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0748/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 10uF | [B30](../../../functional_block_power_supply_bypass/example/example_0737/README.md) |
<!-- pattern-examples:end -->

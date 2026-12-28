<!-- pattern-examples:start -->
# Adafruit Mini Sparkle Motion · example_0003

[board_pattern_lighting_controller](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8f8b04)

[<img src="../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8f8b04 modules">](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/README.md#inside-the-board)

Source · adafruit · 8f8b04 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mini_sparkle_motion_pcb_adafruit_mini_sparkle_motion_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Buffer](../../../../navigation/functional_block/logic/buffer/README.md) | IC5 · 74LVC2G34GW | [B1](../../../functional_block_logic_buffer/example/example_0014/README.md) |
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | X5 · USB Type C | [B2](../../../functional_block_connector_usb/example/example_0103/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0114/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0070/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D3 · RED | [B5](../../../functional_block_indicator_activity/example/example_0210/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10K | [B6](../../../functional_block_communication_i2c_pullups/example/example_0050/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp32/README.md) | X4 · ESP32-MINI-1 | [B7](../../../functional_block_controller_microcontroller_esp32/example/example_0016/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | U2 · RT9080-3.3<br>Output bypass C1 · Output bypass C11 · Output bypass C14 | [B8](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0005/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 1uF | [B9](../../../functional_block_analog_capacitor/example/example_0433/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R3 · 10K | [B10](../../../functional_block_analog_rail_bias/example/example_0425/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10K | [B11](../../../functional_block_analog_resistor/example/example_0218/README.md), [B12](../../../functional_block_analog_resistor/example/example_0219/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q5 · DUAL NPN | [B13](../../../functional_block_analog_transistor/example/example_0050/README.md) |
| [Microphone](../../../../navigation/functional_block/audio/microphone/README.md) | IC2 · ICS-43434<br>Local bypass C10 (inferred) | [B14](../../../functional_block_audio_microphone/example/example_0012/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_0104/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch343/README.md) | IC1 · CH343P | [B15](../../../functional_block_communication_usb_uart_ch343/example/example_0002/README.md) |
| [Power and data · JST SH](../../../../navigation/functional_block/connector/power_and_data/jst/sh/1_mm/README.md) | X2 · 3 pads · 1 mm | [B16](../../../functional_block_connector_contact/example/example_0056/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/dual_row/README.md) | JP3 · 2 × 3 · 2.54 mm | [B17](../../../functional_block_connector_header/example/example_0708/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_0709/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B19](../../../functional_block_input_switch/example/example_0248/README.md), [B20](../../../functional_block_input_switch/example/example_0249/README.md) |
| [Addressable LED](../../../../navigation/functional_block/lighting/addressable_led/ws2812/README.md) | LED1 · WS2812B_SK6805_1515 | [B21](../../../functional_block_lighting_addressable_led_ws2812/example/example_0068/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C15 · 10uF | [B22](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 22uF | [B24](../../../functional_block_power_supply_bypass/example/example_0676/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_0676/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_0676/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 10K | [B27](../../../functional_block_programming_reset_bias/example/example_0041/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | PTC1 · 6V 5A | [B28](../../../functional_block_protection_overcurrent/example/example_0007/README.md) |
<!-- pattern-examples:end -->

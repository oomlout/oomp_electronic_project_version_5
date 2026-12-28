<!-- pattern-examples:start -->
# Tiny Reflow Controller · example_0001

[board_pattern_controller_reflow](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72705e)

[<img src="../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/oomp_normalized/presentation/module_square.svg" width="540" alt="72705e modules">](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/README.md#inside-the-board)

Source · electrolama · 72705e · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_electrolama_tiny_reflow_controller_tiny_reflow_controller_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Thermocouple sensor](../../../../navigation/functional_block/sensor/thermocouple/max31856/README.md) | U3 · MAX31856<br>Local bypass C8 (inferred) | [B1](../../../functional_block_sensor_thermocouple_max31856/example/example_0002/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_0864/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · NX3225GD | [B2](../../../functional_block_clock_crystal/example/example_0071/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · Red | [B3](../../../functional_block_indicator_activity/example/example_0345/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2K2 | [B4](../../../functional_block_communication_i2c_pullups/example/example_0084/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega328/README.md) | U1 · ATMEGA328P-MU<br>Local bypass C11 (inferred) | [B5](../../../functional_block_controller_microcontroller_atmega328/example/example_0007/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_0861/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mcp1700/README.md) | U2 · MCP1700T-3302E-TT<br>Input bypass C12 · Input bypass C4 · Output bypass C5 · Output bypass C6 | [B6](../../../functional_block_power_supply_linear_regulator_mcp1700/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 5 × 100nF · 2 × 10nF | [B7](../../../functional_block_analog_capacitor/example/example_0687/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0692/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0693/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0688/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0689/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0690/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0691/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D3 · 1N4148WS | [B14](../../../functional_block_analog_diode/example/example_0314/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K | [B15](../../../functional_block_analog_rail_bias/example/example_0745/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0746/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0747/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_0748/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 53K6 · 27K | [B19](../../../functional_block_analog_resistor/example/example_0402/README.md), [B20](../../../functional_block_analog_resistor/example/example_0403/README.md), [B21](../../../functional_block_analog_resistor/example/example_0404/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 3 × 2N3904 | [B22](../../../functional_block_analog_transistor/example/example_0121/README.md), [B23](../../../functional_block_analog_transistor/example/example_0122/README.md), [B24](../../../functional_block_analog_transistor/example/example_0123/README.md) |
| [Buzzer](../../../../navigation/functional_block/audio/buzzer/README.md) | LS1 · HYG9605B | [B25](../../../functional_block_audio_buzzer/example/example_0005/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U4 · CH340E<br>Local bypass C13 (inferred) | [B26](../../../functional_block_communication_usb_uart_ch340/example/example_0003/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0862/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J6 · 2 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_1282/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J7 · 2 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_1283/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_1284/README.md), [B30](../../../functional_block_connector_header/example/example_1285/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J10 · 4 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_1286/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | J4 · 2 × 3 · 2.54 mm | [B32](../../../functional_block_connector_header_isp/example/example_0002/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 3 × TERMINAL-BLOCK-1x2 | [B33](../../../functional_block_connector_terminal/example/example_0149/README.md), [B34](../../../functional_block_connector_terminal/example/example_0150/README.md), [B35](../../../functional_block_connector_terminal/example/example_0151/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J3 · MICRO-USB | [B36](../../../functional_block_connector_usb/example/example_0171/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × IT-1109S | [B37](../../../functional_block_input_switch/example/example_0432/README.md), [B38](../../../functional_block_input_switch/example/example_0433/README.md) |
| [3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 100nF · 10uF 16V X5R | [B41](../../../functional_block_power_supply_bypass/example/example_0863/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0865/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0866/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | BLM18KG221SN1D · LBMF1608T100K | [B45](../../../functional_block_power_supply_inductor/example/example_0028/README.md), [B46](../../../functional_block_power_supply_inductor/example/example_0029/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F1 · FUSE | [B47](../../../functional_block_programming_reset/example/example_0101/README.md) |
<!-- pattern-examples:end -->

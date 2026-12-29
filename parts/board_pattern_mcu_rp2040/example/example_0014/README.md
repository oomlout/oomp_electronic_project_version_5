<!-- pattern-examples:start -->
# Adafruit Metro RP2040 · example_0014

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=89d7b0)

[<img src="../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/oomp_normalized/presentation/module_square.svg" width="540" alt="89d7b0 modules">](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/README.md#inside-the-board)

Source · adafruit · 89d7b0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_metro_rp2040_pcb_adafruit_metro_rp2040_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0105/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | ON0 · GREEN | [B2](../../../functional_block_indicator_status_power/example/example_0028/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | L0 · RED | [B3](../../../functional_block_indicator_activity/example/example_0089/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 10K | [B4](../../../functional_block_communication_i2c_pullups/example/example_0076/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | IC2 · RP2040_QFN56<br>Local bypass C14 · Local bypass C15 | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0013/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U1 · NCP1117ST50T3G | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0024/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C19 · Output bypass C20 · Output bypass C3 · Output bypass C6 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0036/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 22pF | [B8](../../../functional_block_analog_capacitor/example/example_0291/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0292/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · MBR120 | [B10](../../../functional_block_analog_diode/example/example_0162/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100K · 2 × 10K + 1 more | [B11](../../../functional_block_analog_rail_bias/example/example_0386/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0387/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0388/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0389/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0545/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K · 2 × 22 ohm + 1 more | [B17](../../../functional_block_analog_resistor/example/example_0201/README.md), [B18](../../../functional_block_analog_resistor/example/example_0202/README.md), [B19](../../../functional_block_analog_resistor/example/example_0349/README.md), [B20](../../../functional_block_analog_resistor/example/example_0203/README.md), [B21](../../../functional_block_analog_resistor/example/example_0204/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHz_12pF | [B22](../../../functional_block_clock_crystal/example/example_0039/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | X5 · 2.1mm | [B23](../../../functional_block_connector_contact/example/example_0042/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 8 pads · 2.54 mm | [B24](../../../functional_block_connector_header/example/example_0685/README.md), [B25](../../../functional_block_connector_header/example/example_0686/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | POWER0 · 8 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_1046/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | SWD0 · 2 × 5 · 1.27 mm | [B27](../../../functional_block_connector_header/example/example_0687/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/dual_row/README.md) | ICSP0 · 2 × 3 · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_0688/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | JP1 · 1 pads | [B29](../../../functional_block_connector_header/example/example_0546/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X3 · USB Type C | [B30](../../../functional_block_connector_usb/example/example_0096/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED2 · WS2812B_3535FULL | [B31](../../../functional_block_indicator_status/example/example_0132/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × SW_RA · DPDT + 1 more | [B32](../../../functional_block_input_switch/example/example_0228/README.md), [B33](../../../functional_block_input_switch/example/example_0129/README.md), [B34](../../../functional_block_input_switch/example/example_0229/README.md), [B35](../../../functional_block_input_switch/example/example_0230/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U6 · W25Q128<br>Local bypass C10 (inferred) | [B36](../../../functional_block_memory_flash/example/example_0022/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | X1 · MICROSD | [B37](../../../functional_block_memory_removable/example/example_0031/README.md) |
| [Bulk](../../../../navigation/functional_block/power_supply/bulk/README.md) | 2 × 47uF/25V | [B38](../../../functional_block_power_supply_bulk/example/example_0006/README.md), [B39](../../../functional_block_power_supply_bulk/example/example_0007/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 0.1uF | [B41](../../../functional_block_power_supply_bypass/example/example_0452/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 5 × 0.1uF · 2 × 1uF + 1 more | [B42](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B46](../../../functional_block_power_supply_bypass/example/example_0624/README.md), [B48](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B50](../../../functional_block_power_supply_bypass/example/example_0752/README.md), [B52](../../../functional_block_power_supply_bypass/example/example_0752/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B47](../../../functional_block_power_supply_bypass/example/example_0049/README.md), [B49](../../../functional_block_power_supply_bypass/example/example_0737/README.md) |
| [1.2V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C16 · 1uF | [B51](../../../functional_block_power_supply_bypass/example/example_0242/README.md) |
| [Input switch](../../../../navigation/functional_block/power_supply/input_switch/README.md) | 2 × DMP3098L | [B53](../../../functional_block_power_supply_input_switch/example/example_0011/README.md), [B54](../../../functional_block_power_supply_input_switch/example/example_0012/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | DEBUG0 · JST_SH3 | [B55](../../../functional_block_programming_debug_port/example/example_0006/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | F2 · FUSE | [B56](../../../functional_block_programming_reset/example/example_0025/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R21 · 10K | [B57](../../../functional_block_programming_reset_bias/example/example_0035/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPB1,27 · TESTPOINTROUND1.5MMNO | [B58](../../../functional_block_test_contact/example/example_0051/README.md), [B59](../../../functional_block_test_contact/example/example_0140/README.md), [B60](../../../functional_block_test_contact/example/example_0141/README.md) |
<!-- pattern-examples:end -->

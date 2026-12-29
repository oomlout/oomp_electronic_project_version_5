<!-- pattern-examples:start -->
# Adafruit Feather RP2040 Original · example_0019

[board_pattern_mcu_rp2040](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_original_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=faf9a0)

[<img src="../../../oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_original_current/oomp_normalized/presentation/module_square.svg" width="540" alt="faf9a0 modules">](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_original_current/README.md#inside-the-board)

Source · adafruit · faf9a0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_feather_rp2040_pcb_adafruit_feather_rp2040_original_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U3 · MCP73831T-2ACI/OT | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0025/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0204/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | ORANGE · RED | [B3](../../../functional_block_indicator_activity/example/example_0246/README.md), [B4](../../../functional_block_indicator_activity/example/example_0247/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/rp2040/README.md) | IC1 · RP2040_QFN56<br>Local bypass C6 · Local bypass C7 · Local bypass C8 | [B5](../../../functional_block_controller_microcontroller_rp2040/example/example_0017/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3<br>Output bypass C4 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0024/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 22pF · 10µF | [B7](../../../functional_block_analog_capacitor/example/example_0071/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0586/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0587/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D4 · MBR540 | [B10](../../../functional_block_analog_diode/example/example_0069/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 2 × 5.1K | [B11](../../../functional_block_analog_rail_bias/example/example_0710/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0349/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_0545/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 1K · 10K | [B15](../../../functional_block_analog_resistor/example/example_0191/README.md), [B16](../../../functional_block_analog_resistor/example/example_0349/README.md), [B17](../../../functional_block_analog_resistor/example/example_0350/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · DMG341 | [B18](../../../functional_block_analog_transistor/example/example_0036/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 12MHZ | [B19](../../../functional_block_clock_crystal/example/example_0067/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/series_resistor/README.md) | 2 × 27 | [B20](../../../functional_block_communication_usb_series_resistor/example/example_0017/README.md), [B21](../../../functional_block_communication_usb_series_resistor/example/example_0018/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 16 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_1257/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | X2 · 2 × 5 · 1.27 mm | [B23](../../../functional_block_connector_header/example/example_1258/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | X1 · 2 pads · 2 mm | [B24](../../../functional_block_connector_jst/example/example_0053/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USB Type C | [B25](../../../functional_block_connector_usb/example/example_0055/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | LED1 · WS2812B3535 | [B26](../../../functional_block_indicator_status/example/example_0358/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × KMR2 | [B27](../../../functional_block_input_switch/example/example_0324/README.md), [B28](../../../functional_block_input_switch/example/example_0416/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/qspi/README.md) | U1 · 2MB Flash<br>Local bypass C16 (inferred) · Local bypass C5 (inferred) | [B29](../../../functional_block_memory_flash_qspi/example/example_0006/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_0483/README.md), [B34](../../../functional_block_power_supply_bypass/example/example_0577/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 3 × 0.1uF | [B30](../../../functional_block_power_supply_bypass/example/example_0483/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0483/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_0483/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C20 · 10µF | [B35](../../../functional_block_power_supply_bypass/example/example_0578/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B36](../../../functional_block_programming_reset_bias/example/example_0037/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 3 × TESTPOINTROUND1.5MMNO · 2 × TPB1,27 | [B37](../../../functional_block_test_contact/example/example_0430/README.md), [B38](../../../functional_block_test_contact/example/example_0431/README.md), [B39](../../../functional_block_test_contact/example/example_0051/README.md), [B40](../../../functional_block_test_contact/example/example_0140/README.md), [B41](../../../functional_block_test_contact/example/example_0141/README.md) |
<!-- pattern-examples:end -->

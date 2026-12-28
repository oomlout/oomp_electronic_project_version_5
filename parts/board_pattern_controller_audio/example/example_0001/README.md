<!-- pattern-examples:start -->
# Spectacle Director Board · example_0001

[board_pattern_controller_audio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ac050a)

[<img src="../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ac050a modules">](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md#inside-the-board)

Source · sparkfun · ac050a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Load switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | U1 · AP2151 | [B1](../../../functional_block_power_supply_load_switch/example/example_0022/README.md) |
| [RC filter](../../../../navigation/functional_block/analog/rc_filter/README.md) | C13 · 0.22uF | [B2](../../../functional_block_analog_rc_filter/example/example_0013/README.md) |
| [Filter](../../../../navigation/functional_block/power_supply/filter/README.md) | FB1 · 30Ω/1.8A | [B3](../../../functional_block_power_supply_filter/example/example_0010/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B4](../../../functional_block_clock_crystal/example/example_0088/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · RESET | [B5](../../../functional_block_programming_reset/example/example_0185/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R3 · 2.2k | [B6](../../../functional_block_communication_i2c_pullups/example/example_0257/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × GREEN · BLUE + 1 more | [B7](../../../functional_block_indicator_activity/example/example_0786/README.md), [B8](../../../functional_block_indicator_activity/example/example_0788/README.md), [B9](../../../functional_block_indicator_activity/example/example_0789/README.md), [B11](../../../functional_block_indicator_activity/example/example_0787/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B10](../../../functional_block_indicator_status_power/example/example_0301/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atsamd21ga/README.md) | U2 · ATSAMD21G-A<br>Local bypass C4 | [B12](../../../functional_block_controller_microcontroller_atsamd21ga/example/example_0007/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · 3.3V<br>Input bypass C8 · Output bypass C10 · Output bypass C9 | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0126/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100k · 10k | [B14](../../../functional_block_analog_rail_bias/example/example_1677/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1678/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1679/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 2 × 310mA/60V/1.6Ω | [B17](../../../functional_block_analog_transistor/example/example_0273/README.md), [B18](../../../functional_block_analog_transistor/example/example_0274/README.md) |
| [Audio](../../../../navigation/functional_block/connector/audio/README.md) | I2C-TRRS · Serial-TRRS | [B19](../../../functional_block_connector_audio/example/example_0045/README.md), [B20](../../../functional_block_connector_audio/example/example_0046/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J1 · USB_MICRO-B_FEMALE-SMT | [B21](../../../functional_block_connector_usb/example/example_0317/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · BTN2 | [B22](../../../functional_block_input_switch/example/example_0637/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U4 · W25Q32FV<br>Local bypass C14 (inferred) | [B23](../../../functional_block_memory_flash/example/example_0055/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C12 · 0.1uF | [B24](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [V_USB rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B26](../../../functional_block_power_supply_bypass/example/example_1259/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1260/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F1 · 500mA | [B28](../../../functional_block_protection_overcurrent/example/example_0064/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 3 × PESD1CAN | [B29](../../../functional_block_protection_transient_suppression/example/example_0077/README.md), [B30](../../../functional_block_protection_transient_suppression/example/example_0078/README.md), [B31](../../../functional_block_protection_transient_suppression/example/example_0079/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 5 × TP-GND · TP-!RESET! + 3 more | [B32](../../../functional_block_test_contact/example/example_0571/README.md), [B33](../../../functional_block_test_contact/example/example_0572/README.md), [B34](../../../functional_block_test_contact/example/example_0573/README.md), [B35](../../../functional_block_test_contact/example/example_0896/README.md), [B36](../../../functional_block_test_contact/example/example_0897/README.md), [B37](../../../functional_block_test_contact/example/example_0898/README.md), [B38](../../../functional_block_test_contact/example/example_0573/README.md), [B39](../../../functional_block_test_contact/example/example_0574/README.md), [B40](../../../functional_block_test_contact/example/example_0575/README.md) |
<!-- pattern-examples:end -->

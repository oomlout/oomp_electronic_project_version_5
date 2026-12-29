<!-- pattern-examples:start -->
# Micro Mod Teensy Lockable · example_0003

[board_pattern_mcu_imxrt](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=521f34)

[<img src="../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/oomp_normalized/presentation/module_square.svg" width="540" alt="521f34 modules">](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/README.md#inside-the-board)

Source · sparkfun · 521f34 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_micro_mod_teensy_processor_micro_mod_teensy_lockable_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · module

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | 32.768kHz · 24MHz | [B1](../../../functional_block_clock_crystal/example/example_0095/README.md), [B2](../../../functional_block_clock_crystal/example/example_0096/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B3](../../../functional_block_indicator_activity/example/example_0461/README.md), [B4](../../../functional_block_indicator_activity/example/example_0462/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/imxrt1062/README.md) | U1 · IMXRT1062DV10X10 | [B5](../../../functional_block_controller_microcontroller_imxrt1062/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.22uF · 2 × 4.7uF + 2 more | [B6](../../../functional_block_analog_capacitor/example/example_0919/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0922/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0923/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0924/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0920/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0921/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 3 × 120mA/40V/370mV | [B12](../../../functional_block_analog_diode/example/example_0376/README.md), [B13](../../../functional_block_analog_diode/example/example_0377/README.md), [B14](../../../functional_block_analog_diode/example/example_0378/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 100k · 2.2M | [B15](../../../functional_block_analog_rail_bias/example/example_1070/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1071/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1072/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1073/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 20V/0.2A/8MHz/1.2Ω/1Vth · 20V/4.2A/52mΩ/1.4W | [B19](../../../functional_block_analog_transistor/example/example_0189/README.md), [B20](../../../functional_block_analog_transistor/example/example_0190/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | MEAS0 · JUMPER-SMT_2_NC_TRACE_SILK | [B21](../../../functional_block_configuration_strap/example/example_0569/README.md) |
| [Micromod](../../../../navigation/functional_block/connector/card_edge/micromod/README.md) | J1 · MICROMOD-2222 | [B22](../../../functional_block_connector_card_edge_micromod/example/example_0006/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U4 · W25QXX128MBIT-6X5<br>Local bypass C29 (inferred) | [B23](../../../functional_block_memory_flash/example/example_0046/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1009/README.md) |
| [VDD_HIGH_CAP rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C27 · 4.7uF | [B26](../../../functional_block_power_supply_bypass/example/example_1010/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | 2 × 120Ω | [B27](../../../functional_block_power_supply_ferrite/example/example_0129/README.md), [B28](../../../functional_block_power_supply_ferrite/example/example_0130/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L2 · 4.7μH | [B29](../../../functional_block_power_supply_inductor/example/example_0046/README.md) |
| [Debug controller](../../../../navigation/functional_block/programming/debug_controller/README.md) | U3 · MKL02Z32VFG4<br>Local bypass C28 (inferred) | [B30](../../../functional_block_programming_debug_controller/example/example_0001/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_1009/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 13 × TEST-POINT3 | [B31](../../../functional_block_test_contact/example/example_0630/README.md), [B32](../../../functional_block_test_contact/example/example_0631/README.md), [B33](../../../functional_block_test_contact/example/example_0632/README.md), [B34](../../../functional_block_test_contact/example/example_0633/README.md), [B35](../../../functional_block_test_contact/example/example_1117/README.md), [B36](../../../functional_block_test_contact/example/example_0634/README.md), [B37](../../../functional_block_test_contact/example/example_0635/README.md), [B38](../../../functional_block_test_contact/example/example_0636/README.md), [B39](../../../functional_block_test_contact/example/example_0637/README.md), [B40](../../../functional_block_test_contact/example/example_0638/README.md), [B41](../../../functional_block_test_contact/example/example_0639/README.md), [B42](../../../functional_block_test_contact/example/example_0640/README.md), [B43](../../../functional_block_test_contact/example/example_0641/README.md) |
<!-- pattern-examples:end -->

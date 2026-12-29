<!-- pattern-examples:start -->
# Minimal P4 · example_0005

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12377b)

[<img src="../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/oomp_normalized/presentation/module_square.svg" width="540" alt="12377b modules">](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/README.md#inside-the-board)

Source · adafruit · 12377b · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_kicad_libraries_minimal_p4_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [+3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 10uF | [B2](../../../functional_block_power_supply_bypass/example/example_0066/README.md), [B7](../../../functional_block_power_supply_bypass/example/example_0069/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_0065/README.md) |
| [/VDD_HP rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 22uF | [B3](../../../functional_block_power_supply_bypass/example/example_0067/README.md), [B11](../../../functional_block_power_supply_bypass/example/example_0063/README.md) |
| [/VDD_FLASH rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 1uF · 0.1uF | [B4](../../../functional_block_power_supply_bypass/example/example_0068/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0064/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 2 × 1uF + 2 more | [B5](../../../functional_block_analog_capacitor/example/example_0037/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0042/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0043/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0044/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0038/README.md), [B13](../../../functional_block_analog_capacitor/example/example_0039/README.md), [B14](../../../functional_block_analog_capacitor/example/example_0040/README.md), [B15](../../../functional_block_analog_capacitor/example/example_0041/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 2.2uH | [B17](../../../functional_block_power_supply_inductor/example/example_0003/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 499k · 2 × 10k + 1 more | [B18](../../../functional_block_analog_rail_bias/example/example_0044/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0045/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_0046/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_0047/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_0048/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 0 | [B22](../../../functional_block_analog_resistor/example/example_0068/README.md), [B24](../../../functional_block_analog_resistor/example/example_0069/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/README.md) | U1 · TLV62569DBV<br>Input bypass C1 (inferred) | [B25](../../../functional_block_power_supply_switching_converter/example/example_0001/README.md), [B1](../../../functional_block_power_supply_bypass/example/example_0062/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/README.md) | U2 · ~ | [B26](../../../functional_block_controller_microcontroller/example/example_0002/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · W25Q128JVS<br>Local bypass C30 · Local bypass C31 | [B27](../../../functional_block_memory_flash/example/example_0002/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 40MHz(+-10 ppm) C501798 | [B28](../../../functional_block_clock_crystal/example/example_0008/README.md) |
<!-- pattern-examples:end -->

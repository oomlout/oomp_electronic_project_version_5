<!-- pattern-examples:start -->
# Ice Tube Clock · example_0001

[board_pattern_display_vfd](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_ice_tube_clock_ice_tube_clock_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c3db2e)

[<img src="../../../oomp_project_github_adafruit_ice_tube_clock_ice_tube_clock_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c3db2e modules">](../../../oomp_project_github_adafruit_ice_tube_clock_ice_tube_clock_current/README.md#inside-the-board)

Source · adafruit · c3db2e · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_ice_tube_clock_ice_tube_clock_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Boost](../../../../navigation/functional_block/power_supply/boost/README.md) | Q2 · IRFD110 | [B1](../../../functional_block_power_supply_boost/example/example_0002/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/atmega168/README.md) | IC1 · ATMEGA168V | [B2](../../../functional_block_controller_microcontroller_atmega168/example/example_0005/README.md) |
| [Driver](../../../../navigation/functional_block/display/driver/max6921/README.md) | IC2 · MAX6921 | [B3](../../../functional_block_display_driver_max6921/example/example_0001/README.md) |
| [Vfd](../../../../navigation/functional_block/display/vfd/README.md) | DIS1 · IV18 | [B4](../../../functional_block_display_vfd/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/lm7805/README.md) | IC3 · 7805T | [B5](../../../functional_block_power_supply_linear_regulator_lm7805/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C10 · 0.1uF | [B6](../../../functional_block_analog_capacitor/example/example_0458/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 1N5817 · 1N4001 | [B7](../../../functional_block_analog_diode/example/example_0261/README.md), [B8](../../../functional_block_analog_diode/example/example_0262/README.md), [B9](../../../functional_block_analog_diode/example/example_0263/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100k · 270k | [B10](../../../functional_block_analog_rail_bias/example/example_0574/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0575/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 1.0 K · 22 | [B12](../../../functional_block_analog_resistor/example/example_0299/README.md), [B13](../../../functional_block_analog_resistor/example/example_0300/README.md) |
| [Speaker](../../../../navigation/functional_block/audio/speaker/README.md) | SPK0 · PS1240 | [B14](../../../functional_block_audio_speaker/example/example_0010/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | BATT0 · CR1220 | [B15](../../../functional_block_battery_coin_cell/example/example_0016/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Q1 · 32.768 khz | [B16](../../../functional_block_clock_crystal/example/example_0053/README.md) |
| [Load capacitor](../../../../navigation/functional_block/clock/load_capacitor/README.md) | 2 × 22pf | [B17](../../../functional_block_clock_load_capacitor/example/example_0013/README.md), [B18](../../../functional_block_clock_load_capacitor/example/example_0014/README.md) |
| [ISP header](../../../../navigation/functional_block/connector/isp/header/2_54_mm/dual_row/README.md) | ISP0 · 2 × 3 · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_1010/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | CT0 · 1 pads | [B20](../../../functional_block_connector_header/example/example_1011/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | CT1 · 1 pads | [B21](../../../functional_block_connector_header/example/example_1012/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/dual_row/README.md) | 2 × 2 × 10 · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_1013/README.md), [B23](../../../functional_block_connector_header/example/example_1014/README.md) |
| [Barrel](../../../../navigation/functional_block/connector/power/barrel/README.md) | J1 · 2.1MMJACK | [B24](../../../functional_block_connector_power_barrel/example/example_0008/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 3 × 31-XX · ALARM | [B25](../../../functional_block_input_switch/example/example_0338/README.md), [B26](../../../functional_block_input_switch/example/example_0339/README.md), [B27](../../../functional_block_input_switch/example/example_0340/README.md), [B28](../../../functional_block_input_switch/example/example_0341/README.md) |
| [+9V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF/25V + 1 more | [B29](../../../functional_block_power_supply_bypass/example/example_0694/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_0696/README.md), [B33](../../../functional_block_power_supply_bypass/example/example_0698/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 220/6VuF | [B30](../../../functional_block_power_supply_bypass/example/example_0695/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_0697/README.md) |
| [Input switch](../../../../navigation/functional_block/power_supply/input_switch/README.md) | Q4 · PFETZVP3306 | [B34](../../../functional_block_power_supply_input_switch/example/example_0015/README.md) |
| [Fuse](../../../../navigation/functional_block/protection/fuse/README.md) | F1 · FUSETE5 | [B35](../../../functional_block_protection_fuse/example/example_0014/README.md) |
<!-- pattern-examples:end -->

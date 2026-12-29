<!-- pattern-examples:start -->
# Adafruit VS1053 Amp Feather Wing · example_0008

[board_pattern_audio_amplifier](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_amp_feather_wing_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a88a2d)

[<img src="../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_amp_feather_wing_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a88a2d modules">](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_amp_feather_wing_current/README.md#inside-the-board)

Source · adafruit · a88a2d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_music_maker_feather_wing_pcb_adafruit_vs1053_amp_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · ABM8G-12.288MHZ-4Y-T3 | [B1](../../../functional_block_clock_crystal/example/example_0047/README.md) |
| [Amplifier](../../../../navigation/functional_block/audio/amplifier/tpa2012/README.md) | U3 · TPA2012 | [B2](../../../functional_block_audio_amplifier_tpa2012/example/example_0001/README.md) |
| [Diode or](../../../../navigation/functional_block/power_supply/diode_or/README.md) | D1 · MBR120 | [B3](../../../functional_block_power_supply_diode_or/example/example_0016/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R16 · 100K | [B4](../../../functional_block_configuration_resistor_network/example/example_0208/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap7312/README.md) | U2 · AP7312-1833W6-7<br>Input bypass C20 | [B5](../../../functional_block_power_supply_linear_regulator_ap7312/example/example_0006/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 10nF · 0.1µF + 1 more | [B6](../../../functional_block_analog_capacitor/example/example_0372/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0373/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0374/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0375/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100K | [B10](../../../functional_block_analog_rail_bias/example/example_0477/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0478/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 100 · 2 × 22 | [B12](../../../functional_block_analog_resistor/example/example_0239/README.md), [B13](../../../functional_block_analog_resistor/example/example_0240/README.md), [B14](../../../functional_block_analog_resistor/example/example_0241/README.md), [B15](../../../functional_block_analog_resistor/example/example_0242/README.md) |
| [Codec](../../../../navigation/functional_block/audio/codec/vs1053/README.md) | U1 · VS1053B<br>Local bypass C8 (inferred) | [B16](../../../functional_block_audio_codec_vs1053/example/example_0001/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_0597/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SOLDERJUMPER · SOLDERJUMPERCLOSED | [B17](../../../functional_block_configuration_strap/example/example_0264/README.md), [B18](../../../functional_block_configuration_strap/example/example_0265/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | MS1 · 30 pads | [B19](../../../functional_block_connector_feather/example/example_0020/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 12 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_0827/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | JP3 · 13 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_0828/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | JP5 · 1 pads | [B22](../../../functional_block_connector_header/example/example_0829/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 2 × 3.5mm | [B23](../../../functional_block_connector_terminal/example/example_0097/README.md), [B24](../../../functional_block_connector_terminal/example/example_0098/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · KMR2 | [B25](../../../functional_block_input_switch/example/example_0300/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | CN1 · 2908-05WB-M6 | [B26](../../../functional_block_memory_removable/example/example_0041/README.md) |
| [AVDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.1µF | [B27](../../../functional_block_power_supply_bypass/example/example_0597/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10µF | [B29](../../../functional_block_power_supply_bypass/example/example_0116/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C19 · 1µF | [B30](../../../functional_block_power_supply_bypass/example/example_0598/README.md) |
| [Ferrite](../../../../navigation/functional_block/power_supply/ferrite/README.md) | 2 × FERITTE | [B31](../../../functional_block_power_supply_ferrite/example/example_0082/README.md), [B32](../../../functional_block_power_supply_ferrite/example/example_0083/README.md) |
<!-- pattern-examples:end -->

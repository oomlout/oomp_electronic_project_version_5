<!-- pattern-examples:start -->
# cryptoshield · example_0002

[board_pattern_security](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a87b0)

[<img src="../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7a87b0 modules">](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/README.md#inside-the-board)

Source · sparkfun · 7a87b0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | STAT0 · GREEN | [B1](../../../functional_block_indicator_activity/example/example_0642/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0091/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0092/README.md) |
| [Realtime](../../../../navigation/functional_block/clock/realtime/ds3231/README.md) | U7 · DS3231M<br>Local bypass C1 | [B4](../../../functional_block_clock_realtime_ds3231/example/example_0006/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B5](../../../functional_block_analog_capacitor/example/example_1235/README.md), [B6](../../../functional_block_analog_capacitor/example/example_1236/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10K · 4.7K | [B7](../../../functional_block_analog_rail_bias/example/example_1459/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_1460/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10K | [B9](../../../functional_block_analog_resistor/example/example_0870/README.md), [B10](../../../functional_block_analog_resistor/example/example_0871/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · BSS138 | [B11](../../../functional_block_analog_transistor/example/example_0249/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | BAT1 · 3V | [B12](../../../functional_block_battery_coin_cell/example/example_0028/README.md) |
| [Oscillator](../../../../navigation/functional_block/clock/oscillator/README.md) | U2 · 33mhz<br>Local bypass C10 (inferred) · Local bypass C11 (inferred) | [B13](../../../functional_block_clock_oscillator/example/example_0008/README.md), [B23](../../../functional_block_power_supply_bypass/example/example_1166/README.md), [B24](../../../functional_block_power_supply_bypass/example/example_1166/README.md) |
| [Rfid](../../../../navigation/functional_block/communication/rfid/README.md) | U3 · ID-12/20SMD | [B14](../../../functional_block_communication_rfid/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-PAD-2-NOYES_SILK | [B15](../../../functional_block_configuration_strap/example/example_0759/README.md), [B16](../../../functional_block_configuration_strap/example/example_0760/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U4 · 32 pads · 2.54 mm | [B17](../../../functional_block_connector_arduino/example/example_0044/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | JP1 · 1 pads | [B18](../../../functional_block_connector_header/example/example_2154/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 3 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2155/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP3 · 6 pads · 2.54 mm | [B20](../../../functional_block_connector_header/example/example_2156/README.md) |
| [Inverter](../../../../navigation/functional_block/logic/inverter/README.md) | U1 · 74LVC1G04 | [B21](../../../functional_block_logic_inverter/example/example_0009/README.md) |
| [Eeprom](../../../../navigation/functional_block/memory/eeprom/ataes132/README.md) | U5 · ATAES132<br>Local bypass C7 (inferred) | [B22](../../../functional_block_memory_eeprom_ataes132/example/example_0001/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 2200pf | [B30](../../../functional_block_power_supply_bypass/example/example_1167/README.md), [B31](../../../functional_block_power_supply_bypass/example/example_1167/README.md) |
| [Debug port](../../../../navigation/functional_block/programming/debug_port/README.md) | J1 · AVR_SPI_PRG_6PTH | [B33](../../../functional_block_programming_debug_port/example/example_0034/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S2 · Reset | [B34](../../../functional_block_programming_reset/example/example_0161/README.md) |
| [Authentication](../../../../navigation/functional_block/security/authentication/atecc108/README.md) | U9 · ATECC108<br>Local bypass C2 (inferred) | [B35](../../../functional_block_security_authentication_atecc108/example/example_0001/README.md), [B26](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Authentication](../../../../navigation/functional_block/security/authentication/atsha204/README.md) | U8 · ATSHA204_SOIC8<br>Local bypass C3 (inferred) | [B36](../../../functional_block_security_authentication_atsha204/example/example_0001/README.md), [B27](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Tpm](../../../../navigation/functional_block/security/tpm/at97sc3204t/README.md) | U6 · AT97SC3204T<br>Local bypass C4 (inferred) · Local bypass C5 (inferred) · Local bypass C9 (inferred) | [B37](../../../functional_block_security_tpm_at97sc3204t/example/example_0001/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1166/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1167/README.md), [B32](../../../functional_block_power_supply_bypass/example/example_1167/README.md) |
<!-- pattern-examples:end -->

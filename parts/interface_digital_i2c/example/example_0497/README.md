<!-- atlas-category:start -->
# I²C · cryptoshield

[Atlas](../../../../navigation/atlas/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0497 · 7a87b0

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/README.md) · [Board pattern](../../../board_pattern_security_shield_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_crypto_shield_cryptoshield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 59.69 × 53.34 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | M06NO_SILK_FEMALE_PTH | 3 → SCL, 4 → SDA | Signal names on the same connector | [B20](../../../functional_block_connector_header/example/example_2156/README.md) |
| U4 | ARDUINO_R3_SHIELD | SCL → SCL_IN, SDA → SDA_IN | Signal names on the same connector | [B17](../../../functional_block_connector_arduino/example/example_0044/README.md) |
| U5 | ATAES132 | 5 → SDA, 6 → SCL | Signal names on the same device | [B22](../../../functional_block_memory_eeprom_ataes132/example/example_0001/README.md) |
| U6 | AT97SC3204T | 1 → SDA, 2 → SCL | Signal names on the same device | [B37](../../../functional_block_security_tpm_at97sc3204t/example/example_0001/README.md) |
| U7 | DS3231M | 7 → SDA, 8 → SCL | Signal names on the same device | [B4](../../../functional_block_clock_realtime_ds3231/example/example_0006/README.md) |
| U8 | ATSHA204_SOIC8 | 5 → SDA, 6 → SCL | Signal names on the same device | [B36](../../../functional_block_security_authentication_atsha204/example/example_0001/README.md) |
| U9 | ATECC108 | 5 → SDA, 6 → SCL | Signal names on the same device | [B35](../../../functional_block_security_authentication_atecc108/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on cryptoshield](summary.svg)](summary.svg)
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qwiic GPS RTK ublox NEO M8 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0245 · 83f40f

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_gps_rtk_qwiic_gps_rtk_ublox_neo_m8_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R7 | 2.2k | 1 → SCL/SCK, 2 → Net-(JP5-Pad3) | Optional via JP5 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0111/README.md) |
| R8 | 2.2k | 1 → SDA/~{CS}, 2 → Net-(JP5-Pad1) | Optional via JP5 to 3.3V. Jumper state unknown | [B2](../../../functional_block_communication_i2c_pullups/example/example_0111/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# I²C bus pull-up resistor · Adafruit FT232 H

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0349 · b60507

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_ft232_h_breakout_pcb_adafruit_ft232_h_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 12K | 1 → D0/SCL/SCK, 2 → +3V3 | Direct pull-up to +3V3 | [B7](../../../functional_block_communication_i2c_pullups/example/example_0064/README.md) |
| R11 | 12K | 1 → D1/SDA/MOSI, 2 → +3V3 | Direct pull-up to +3V3 | [B7](../../../functional_block_communication_i2c_pullups/example/example_0064/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

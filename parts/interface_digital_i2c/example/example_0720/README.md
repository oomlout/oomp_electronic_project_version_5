<!-- atlas-category:start -->
# I²C · Adafruit MCP9600

[Navigation](../../../../navigation/README.md) / [Interface](../../../interface/README.md) / [Digital buses](../../../interface_digital/README.md) / [I²C](../../README.md)

interface_digital_i2c · example_0720 · b300ea

SDA carries data and SCL supplies the clock. Check the pull-ups, voltage domains and address selection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mcp9600_pcb_adafruit_mcp9600_current/README.md) · [Board pattern](../../../board_pattern_sensor_temperature_thermocouple/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mcp9600_pcb_adafruit_mcp9600_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

Board bounds 24.13 × 20.32 mm. Red marks show the listed references in front view. The outline follows the saved PCB geometry.

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| JP3 | HEADER-1X970MIL | 6 → SDA, 7 → SCL | Signal names on the same connector | [B12](../../../functional_block_connector_header/example/example_0912/README.md) |
| U1 | MCP9600 | P$19 → SCL, P$20 → SDA | Signal names on the same device | [B2](../../../functional_block_sensor_environmental_mcp9600/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.

[![I²C on Adafruit MCP9600](summary.svg)](summary.svg)
<!-- atlas-category:end -->

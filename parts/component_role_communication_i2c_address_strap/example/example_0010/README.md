<!-- atlas-category:start -->
# Address strap · Adafruit AS7331 UV UVA UVB UVC Sensor

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [Address strap](../../README.md)

component_role_communication_i2c_address_strap · example_0010 · 0d1b47

Selects a hardware bus address.

[Board overview](../../../oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/README.md) · [Board pattern](../../../board_pattern_sensor_optical_ultraviolet/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_as7331_uv_uva_uvb_uvc_sensor_pcb_adafruit_as7331_uv_uva_uvb_uvc_sensor_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Address strap principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| SJ2 | SOLDERJUMPER | 1 → ADDR0, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B9](../../../functional_block_configuration_address/example/example_0006/README.md) |
| SJ3 | SOLDERJUMPER | 1 → ADDR1, 2 → 3.3V | Address selector candidate. Verify input function and jumper state | [B10](../../../functional_block_configuration_address/example/example_0007/README.md) |

Trace the configuration link to a documented address input and its available logic levels. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->

<!-- atlas-category:start -->
# Reset bias resistor · Adafruit Qualia S3 RGB666

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0219 · 9d26c0

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/README.md) · [Board pattern](../../../board_pattern_display_parallel/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qualia_s3_rgb666_pcb_adafruit_qualia_s3_rgb666_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R16 | 10K | 1 → ~{RESET}, 2 → 3.3V | Reset connected to 3.3V | [B57](../../../functional_block_programming_reset_bias/example/example_0046/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
